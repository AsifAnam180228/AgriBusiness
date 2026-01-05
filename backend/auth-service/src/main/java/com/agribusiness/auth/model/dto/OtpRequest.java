package com.agribusiness.auth.model.dto;

import com.agribusiness.auth.model.entity.OtpRecord;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Data;

@Data
public class OtpRequest {

    @NotBlank(message = "Phone number is required")
    private String phoneNumber;

    @NotNull(message = "OTP type is required")
    private OtpRecord.OtpType type;
}
