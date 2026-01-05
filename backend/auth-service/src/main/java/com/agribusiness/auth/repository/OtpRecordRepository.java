package com.agribusiness.auth.repository;

import com.agribusiness.auth.model.entity.OtpRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.time.LocalDateTime;
import java.util.Optional;

@Repository
public interface OtpRecordRepository extends JpaRepository<OtpRecord, Long> {

    Optional<OtpRecord> findTopByPhoneNumberAndTypeAndVerifiedFalseOrderByCreatedAtDesc(
            String phoneNumber, OtpRecord.OtpType type);

    void deleteByExpiryTimeBefore(LocalDateTime date);

    long countByPhoneNumberAndCreatedAtAfter(String phoneNumber, LocalDateTime since);
}
