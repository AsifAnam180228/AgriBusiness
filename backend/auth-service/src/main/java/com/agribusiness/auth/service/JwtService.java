package com.agribusiness.auth.service;

import com.agribusiness.auth.model.entity.User;

public interface JwtService {

    String generateAccessToken(User user);

    boolean validateToken(String token);

    String extractPhoneNumber(String token);

    Long extractUserId(String token);
}
