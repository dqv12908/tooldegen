module reputa_market::marketplace {
    use std::signer;
    use std::string::{Self, String};
    use std::vector;
    use aptos_framework::account;
    use aptos_framework::event::{Self, EventHandle};
    use aptos_framework::timestamp;

    /// Errors
    const E_LISTING_NOT_EXISTS: u64 = 1;
    const E_UNAUTHORIZED: u64 = 2;
    const E_LISTING_EXPIRED: u64 = 3;

    /// Listing structure
    struct Listing has store {
        id: String,
        seller: address,
        token_name: String,
        token_amount: u64,
        price_per_token: u64,
        total_value: u64,
        active: bool,
        created_at: u64,
        expires_at: u64,
    }

    /// Global marketplace
    struct Marketplace has key {
        listings: vector<Listing>,
        next_listing_id: u64,
    }

    /// Marketplace events
    struct ListingCreatedEvent has drop, store {
        listing_id: String,
        seller: address,
        token_name: String,
        token_amount: u64,
        price_per_token: u64,
    }

    struct ListingRemovedEvent has drop, store {
        listing_id: String,
        seller: address,
    }

    struct MarketplaceEvents has key {
        listing_created_events: EventHandle<ListingCreatedEvent>,
        listing_removed_events: EventHandle<ListingRemovedEvent>,
    }

    /// Initialize marketplace
    public entry fun initialize(admin: &signer) {
        let admin_addr = signer::address_of(admin);
        
        if (!exists<Marketplace>(admin_addr)) {
            move_to(admin, Marketplace {
                listings: vector::empty<Listing>(),
                next_listing_id: 1,
            });
        };

        if (!exists<MarketplaceEvents>(admin_addr)) {
            move_to(admin, MarketplaceEvents {
                listing_created_events: account::new_event_handle<ListingCreatedEvent>(admin),
                listing_removed_events: account::new_event_handle<ListingRemovedEvent>(admin),
            });
        };
    }

    /// Create new listing
    public entry fun create_listing(
        seller: &signer,
        marketplace_addr: address,
        token_name: String,
        token_amount: u64,
        price_per_token: u64,
        duration_hours: u64,
    ) acquires Marketplace, MarketplaceEvents {
        let seller_addr = signer::address_of(seller);
        assert!(exists<Marketplace>(marketplace_addr), E_LISTING_NOT_EXISTS);

        let marketplace = borrow_global_mut<Marketplace>(marketplace_addr);
        let listing_id = u64_to_string(marketplace.next_listing_id);
        marketplace.next_listing_id = marketplace.next_listing_id + 1;

        let now = timestamp::now_seconds();
        let expires_at = now + (duration_hours * 3600);

        let listing = Listing {
            id: listing_id,
            seller: seller_addr,
            token_name,
            token_amount,
            price_per_token,
            total_value: token_amount * price_per_token,
            active: true,
            created_at: now,
            expires_at,
        };

        vector::push_back(&mut marketplace.listings, listing);

        // Emit event
        if (exists<MarketplaceEvents>(marketplace_addr)) {
            let events = borrow_global_mut<MarketplaceEvents>(marketplace_addr);
            event::emit_event(&mut events.listing_created_events, ListingCreatedEvent {
                listing_id,
                seller: seller_addr,
                token_name,
                token_amount,
                price_per_token,
            });
        };
    }

    /// Remove listing
    public entry fun remove_listing(
        seller: &signer,
        marketplace_addr: address,
        listing_id: String,
    ) acquires Marketplace, MarketplaceEvents {
        let seller_addr = signer::address_of(seller);
        assert!(exists<Marketplace>(marketplace_addr), E_LISTING_NOT_EXISTS);

        let marketplace = borrow_global_mut<Marketplace>(marketplace_addr);
        let listings = &mut marketplace.listings;
        
        let i = 0;
        let len = vector::length(listings);
        while (i < len) {
            let listing = vector::borrow_mut(listings, i);
            if (listing.id == listing_id && listing.seller == seller_addr) {
                listing.active = false;
                
                // Emit event
                if (exists<MarketplaceEvents>(marketplace_addr)) {
                    let events = borrow_global_mut<MarketplaceEvents>(marketplace_addr);
                    event::emit_event(&mut events.listing_removed_events, ListingRemovedEvent {
                        listing_id,
                        seller: seller_addr,
                    });
                };
                break
            };
            i = i + 1;
        };
    }

    /// Get all active listings (view function)
    #[view]
    public fun get_active_listings(marketplace_addr: address): vector<String> acquires Marketplace {
        assert!(exists<Marketplace>(marketplace_addr), E_LISTING_NOT_EXISTS);
        let marketplace = borrow_global<Marketplace>(marketplace_addr);
        let active_listings = vector::empty<String>();
        
        let i = 0;
        let len = vector::length(&marketplace.listings);
        let now = timestamp::now_seconds();
        
        while (i < len) {
            let listing = vector::borrow(&marketplace.listings, i);
            if (listing.active && listing.expires_at > now) {
                vector::push_back(&mut active_listings, listing.id);
            };
            i = i + 1;
        };
        
        active_listings
    }

    /// Helper function to convert u64 to string (simplified)
    fun u64_to_string(value: u64): String {
        if (value == 0) {
            return string::utf8(b"0")
        };
        
        let buffer = vector::empty<u8>();
        while (value != 0) {
            vector::push_back(&mut buffer, ((value % 10) as u8) + 48);
            value = value / 10;
        };
        
        vector::reverse(&mut buffer);
        string::utf8(buffer)
    }
} 