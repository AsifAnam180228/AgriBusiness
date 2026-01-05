package com.agribusiness.auth.service.impl;

import com.agribusiness.auth.service.OtpService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;

import java.util.HashMap;
import java.util.Map;

@Service
@RequiredArgsConstructor
@Slf4j
public class OtpServiceImpl implements OtpService {

    private final KafkaTemplate<String, Object> kafkaTemplate;

    @Override
    public void sendOtpSms(String phoneNumber, String otpCode) {
        Map<String, Object> notificationData = new HashMap<>();
        notificationData.put("type", "SMS");
        notificationData.put("recipient", phoneNumber);
        notificationData.put("message", String.format("Your AgriPlatform OTP is: %s. Valid for 5 minutes.", otpCode));
        notificationData.put("priority", "HIGH");

        kafkaTemplate.send("notification.send", notificationData);
        log.info("OTP SMS notification sent to: {}", phoneNumber);
    }

    @Override
    public void sendOtpEmail(String email, String otpCode) {
        Map<String, Object> notificationData = new HashMap<>();
        notificationData.put("type", "EMAIL");
        notificationData.put("recipient", email);
        notificationData.put("subject", "AgriPlatform OTP Verification");
        notificationData.put("message", String.format("Your verification code is: %s", otpCode));
        notificationData.put("priority", "HIGH");

        kafkaTemplate.send("notification.send", notificationData);
        log.info("OTP Email notification sent to: {}", email);
    }
}
