module reputa_market::profile {
    use std::signer;
    use std::string::{Self, String};
    use std::vector;
    use aptos_framework::account;
    use aptos_framework::event::{Self, EventHandle};

    /// Errors
    const E_PROFILE_EXISTS: u64 = 1;
    const E_PROFILE_NOT_EXISTS: u64 = 2;
    const E_UNAUTHORIZED: u64 = 3;

    /// User profile structure
    struct UserProfile has key {
        owner: address,
        display_name: String,
        bio: String,
        total_trades: u64,
        successful_trades: u64,
        total_rating: u64,
        rating_count: u64,
        verified: bool,
        created_at: u64,
    }

    /// Rating event
    struct RatingEvent has drop, store {
        rater: address,
        rated: address,
        rating: u8,
        trade_id: String,
    }

    /// Profile events
    struct ProfileEvents has key {
        rating_events: EventHandle<RatingEvent>,
    }

    /// Initialize profile for user
    public entry fun create_profile(
        account: &signer,
        display_name: String,
        bio: String,
    ) {
        let account_addr = signer::address_of(account);
        
        assert!(!exists<UserProfile>(account_addr), E_PROFILE_EXISTS);

        let profile = UserProfile {
            owner: account_addr,
            display_name,
            bio,
            total_trades: 0,
            successful_trades: 0,
            total_rating: 0,
            rating_count: 0,
            verified: false,
            created_at: aptos_framework::timestamp::now_seconds(),
        };

        move_to(account, profile);

        if (!exists<ProfileEvents>(account_addr)) {
            move_to(account, ProfileEvents {
                rating_events: account::new_event_handle<RatingEvent>(account),
            });
        };
    }

    /// Update profile information
    public entry fun update_profile(
        account: &signer,
        display_name: String,
        bio: String,
    ) acquires UserProfile {
        let account_addr = signer::address_of(account);
        assert!(exists<UserProfile>(account_addr), E_PROFILE_NOT_EXISTS);

        let profile = borrow_global_mut<UserProfile>(account_addr);
        profile.display_name = display_name;
        profile.bio = bio;
    }

    /// Rate another user after successful trade
    public entry fun rate_user(
        rater: &signer,
        rated_address: address,
        rating: u8,
        trade_id: String,
    ) acquires UserProfile, ProfileEvents {
        assert!(rating >= 1 && rating <= 5, E_UNAUTHORIZED);
        assert!(exists<UserProfile>(rated_address), E_PROFILE_NOT_EXISTS);

        let profile = borrow_global_mut<UserProfile>(rated_address);
        profile.total_rating = profile.total_rating + (rating as u64);
        profile.rating_count = profile.rating_count + 1;

        // Emit rating event
        let events = borrow_global_mut<ProfileEvents>(rated_address);
        event::emit_event(&mut events.rating_events, RatingEvent {
            rater: signer::address_of(rater),
            rated: rated_address,
            rating,
            trade_id,
        });
    }

    /// Mark trade as completed
    public entry fun complete_trade(
        account: &signer,
        success: bool,
    ) acquires UserProfile {
        let account_addr = signer::address_of(account);
        assert!(exists<UserProfile>(account_addr), E_PROFILE_NOT_EXISTS);

        let profile = borrow_global_mut<UserProfile>(account_addr);
        profile.total_trades = profile.total_trades + 1;
        
        if (success) {
            profile.successful_trades = profile.successful_trades + 1;
        };
    }

    /// Get user profile (view function)
    #[view]
    public fun get_profile(account_addr: address): (String, String, u64, u64, u64, u64, bool) acquires UserProfile {
        assert!(exists<UserProfile>(account_addr), E_PROFILE_NOT_EXISTS);
        let profile = borrow_global<UserProfile>(account_addr);
        (
            profile.display_name,
            profile.bio,
            profile.total_trades,
            profile.successful_trades,
            profile.total_rating,
            profile.rating_count,
            profile.verified
        )
    }

    /// Calculate average rating
    #[view]
    public fun get_average_rating(account_addr: address): u64 acquires UserProfile {
        assert!(exists<UserProfile>(account_addr), E_PROFILE_NOT_EXISTS);
        let profile = borrow_global<UserProfile>(account_addr);
        
        if (profile.rating_count == 0) {
            return 0
        };
        
        profile.total_rating / profile.rating_count
    }
} 