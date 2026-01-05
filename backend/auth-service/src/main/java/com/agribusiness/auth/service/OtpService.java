package com.agribusiness.auth.service;

public interface OtpService {

    void sendOtpSms(String phoneNumber, String otpCode);

    void sendOtpEmail(String email, String otpCode);
}
