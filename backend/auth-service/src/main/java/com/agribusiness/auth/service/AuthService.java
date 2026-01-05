package com.agribusiness.auth.service;

import com.agribusiness.auth.model.dto.*;
import com.agribusiness.auth.model.entity.OtpRecord;

public interface AuthService {

    AuthResponse register(RegisterRequest request);

    void sendOtp(OtpRequest request);

    AuthResponse verifyOtp(OtpVerificationRequest request);

    AuthResponse login(LoginRequest request);

    AuthResponse refreshToken(String refreshToken);

    void logout(String token);

    void forgotPassword(String phoneNumber);

    void resetPassword(String phoneNumber, String otpCode, String newPassword);

    boolean validateToken(String token);
}
