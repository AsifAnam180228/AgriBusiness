package com.agribusiness.gateway;

import org.springframework.cloud.gateway.filter.ratelimit.KeyResolver;
import org.springframework.cloud.gateway.filter.ratelimit.RedisRateLimiter;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import reactor.core.publisher.Mono;

/**
 * Gateway Configuration
 * Configures rate limiting and key resolvers
 */
@Configuration
public class GatewayConfig {

    /**
     * Rate limiter configuration
     * Allows 100 requests per second with a burst capacity of 200
     */
    @Bean
    public RedisRateLimiter redisRateLimiter() {
        return new RedisRateLimiter(100, 200, 1);
    }

    /**
     * Key resolver for rate limiting based on user principal
     * Falls back to IP address if no user is authenticated
     */
    @Bean
    public KeyResolver userKeyResolver() {
        return exchange -> Mono.just(
            exchange.getRequest()
                .getHeaders()
                .getFirst("X-Forwarded-For") != null
                    ? exchange.getRequest().getHeaders().getFirst("X-Forwarded-For")
                    : exchange.getRequest().getRemoteAddress().getAddress().getHostAddress()
        );
    }
}
