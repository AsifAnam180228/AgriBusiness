package com.agribusiness.auth.service.impl;

import com.agribusiness.auth.model.dto.*;
import com.agribusiness.auth.model.entity.OtpRecord;
import com.agribusiness.auth.model.entity.RefreshToken;
import com.agribusiness.auth.model.entity.User;
import com.agribusiness.auth.repository.OtpRecordRepository;
import com.agribusiness.auth.repository.RefreshTokenRepository;
import com.agribusiness.auth.repository.UserRepository;
import com.agribusiness.auth.service.AuthService;
import com.agribusiness.auth.service.JwtService;
import com.agribusiness.auth.service.OtpService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.Random;
import java.util.UUID;

@Service
@RequiredArgsConstructor
@Slf4j
@Transactional
public class AuthServiceImpl implements AuthService {

    private final UserRepository userRepository;
    private final RefreshTokenRepository refreshTokenRepository;
    private final OtpRecordRepository otpRecordRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;
    private final OtpService otpService;

    @Override
    public AuthResponse register(RegisterRequest request) {
        // Check if user already exists
        if (userRepository.existsByPhoneNumber(request.getPhoneNumber())) {
            throw new RuntimeException("Phone number already registered");
        }

        // Create new user
        User user = User.builder()
                .phoneNumber(request.getPhoneNumber())
                .email(request.getEmail())
                .password(passwordEncoder.encode(request.getPassword()))
                .role(request.getRole())
                .status(User.UserStatus.ACTIVE)
                .district(request.getDistrict())
                .phoneVerified(false)
                .emailVerified(false)
                .failedLoginAttempts(0)
                .build();

        user = userRepository.save(user);

        // Send OTP for verification
        sendOtp(OtpRequest.builder()
                .phoneNumber(request.getPhoneNumber())
                .type(OtpRecord.OtpType.REGISTRATION)
                .build());

        log.info("User registered successfully: {}", user.getPhoneNumber());

        // Generate tokens
        return generateAuthResponse(user, null);
    }

    @Override
    public void sendOtp(OtpRequest request) {
        // Rate limiting check
        long recentOtpCount = otpRecordRepository.countByPhoneNumberAndCreatedAtAfter(
                request.getPhoneNumber(),
                LocalDateTime.now().minusHours(1)
        );

        if (recentOtpCount >= 10) {
            throw new RuntimeException("Too many OTP requests. Please try after 1 hour");
        }

        // Generate 6-digit OTP
        String otpCode = String.format("%06d", new Random().nextInt(999999));

        // Save OTP record
        OtpRecord otpRecord = OtpRecord.builder()
                .phoneNumber(request.getPhoneNumber())
                .otpCode(otpCode)
                .type(request.getType())
                .expiryTime(LocalDateTime.now().plusMinutes(5))
                .verificationAttempts(0)
                .verified(false)
                .build();

        otpRecordRepository.save(otpRecord);

        // Send OTP via SMS (integration with SMS gateway)
        otpService.sendOtpSms(request.getPhoneNumber(), otpCode);

        log.info("OTP sent to: {}", request.getPhoneNumber());
    }

    @Override
    public AuthResponse verifyOtp(OtpVerificationRequest request) {
        OtpRecord otpRecord = otpRecordRepository
                .findTopByPhoneNumberAndTypeAndVerifiedFalseOrderByCreatedAtDesc(
                        request.getPhoneNumber(),
                        OtpRecord.OtpType.LOGIN
                )
                .orElseThrow(() -> new RuntimeException("No valid OTP found"));

        // Check expiry
        if (otpRecord.getExpiryTime().isBefore(LocalDateTime.now())) {
            throw new RuntimeException("OTP has expired");
        }

        // Check attempts
        if (otpRecord.getVerificationAttempts() >= 3) {
            throw new RuntimeException("Maximum verification attempts exceeded");
        }

        // Verify OTP
        if (!otpRecord.getOtpCode().equals(request.getOtpCode())) {
            otpRecord.setVerificationAttempts(otpRecord.getVerificationAttempts() + 1);
            otpRecordRepository.save(otpRecord);
            throw new RuntimeException("Invalid OTP");
        }

        // Mark as verified
        otpRecord.setVerified(true);
        otpRecordRepository.save(otpRecord);

        // Get user and update verification status
        User user = userRepository.findByPhoneNumber(request.getPhoneNumber())
                .orElseThrow(() -> new RuntimeException("User not found"));

        user.setPhoneVerified(true);
        user.setLastLoginAt(LocalDateTime.now());
        userRepository.save(user);

        return generateAuthResponse(user, request.getDeviceInfo());
    }

    @Override
    public AuthResponse login(LoginRequest request) {
        User user = userRepository.findByPhoneNumber(request.getPhoneNumber())
                .orElseThrow(() -> new RuntimeException("Invalid credentials"));

        // Check if account is locked
        if (user.getAccountLockedUntil() != null &&
                user.getAccountLockedUntil().isAfter(LocalDateTime.now())) {
            throw new RuntimeException("Account is locked. Try again later");
        }

        // Verify password
        if (!passwordEncoder.matches(request.getPassword(), user.getPassword())) {
            // Increment failed attempts
            user.setFailedLoginAttempts(user.getFailedLoginAttempts() + 1);

            // Lock account after 5 failed attempts
            if (user.getFailedLoginAttempts() >= 5) {
                user.setAccountLockedUntil(LocalDateTime.now().plusHours(1));
            }

            userRepository.save(user);
            throw new RuntimeException("Invalid credentials");
        }

        // Reset failed attempts on successful login
        user.setFailedLoginAttempts(0);
        user.setAccountLockedUntil(null);
        user.setLastLoginAt(LocalDateTime.now());
        userRepository.save(user);

        return generateAuthResponse(user, request.getDeviceInfo());
    }

    @Override
    public AuthResponse refreshToken(String refreshToken) {
        RefreshToken token = refreshTokenRepository.findByToken(refreshToken)
                .orElseThrow(() -> new RuntimeException("Invalid refresh token"));

        if (token.isRevoked() || token.getExpiryDate().isBefore(LocalDateTime.now())) {
            throw new RuntimeException("Refresh token expired or revoked");
        }

        User user = token.getUser();
        return generateAuthResponse(user, token.getDeviceInfo());
    }

    @Override
    public void logout(String token) {
        refreshTokenRepository.findByToken(token).ifPresent(refreshToken -> {
            refreshToken.setRevoked(true);
            refreshTokenRepository.save(refreshToken);
        });
    }

    @Override
    public void forgotPassword(String phoneNumber) {
        userRepository.findByPhoneNumber(phoneNumber)
                .orElseThrow(() -> new RuntimeException("User not found"));

        sendOtp(OtpRequest.builder()
                .phoneNumber(phoneNumber)
                .type(OtpRecord.OtpType.PASSWORD_RESET)
                .build());
    }

    @Override
    public void resetPassword(String phoneNumber, String otpCode, String newPassword) {
        OtpRecord otpRecord = otpRecordRepository
                .findTopByPhoneNumberAndTypeAndVerifiedFalseOrderByCreatedAtDesc(
                        phoneNumber,
                        OtpRecord.OtpType.PASSWORD_RESET
                )
                .orElseThrow(() -> new RuntimeException("No valid OTP found"));

        if (!otpRecord.getOtpCode().equals(otpCode) ||
                otpRecord.getExpiryTime().isBefore(LocalDateTime.now())) {
            throw new RuntimeException("Invalid or expired OTP");
        }

        User user = userRepository.findByPhoneNumber(phoneNumber)
                .orElseThrow(() -> new RuntimeException("User not found"));

        user.setPassword(passwordEncoder.encode(newPassword));
        userRepository.save(user);

        otpRecord.setVerified(true);
        otpRecordRepository.save(otpRecord);
    }

    @Override
    public boolean validateToken(String token) {
        return jwtService.validateToken(token);
    }

    private AuthResponse generateAuthResponse(User user, String deviceInfo) {
        String accessToken = jwtService.generateAccessToken(user);
        String refreshToken = UUID.randomUUID().toString();

        // Save refresh token
        RefreshToken token = RefreshToken.builder()
                .token(refreshToken)
                .user(user)
                .expiryDate(LocalDateTime.now().plusDays(7))
                .deviceInfo(deviceInfo)
                .revoked(false)
                .build();

        refreshTokenRepository.save(token);

        return AuthResponse.builder()
                .accessToken(accessToken)
                .refreshToken(refreshToken)
                .expiresIn(900) // 15 minutes
                .user(AuthResponse.UserInfo.builder()
                        .id(user.getId())
                        .phoneNumber(user.getPhoneNumber())
                        .email(user.getEmail())
                        .role(user.getRole().name())
                        .district(user.getDistrict())
                        .build())
                .build();
    }
}
