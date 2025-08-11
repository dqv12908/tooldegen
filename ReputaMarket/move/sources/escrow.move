module reputa_market::escrow {
    use std::signer;
    use std::string::{Self, String};
    use aptos_framework::coin::{Self, Coin};
    use aptos_framework::aptos_coin::AptosCoin;
    use aptos_framework::account;
    use aptos_framework::event::{Self, EventHandle};
    use aptos_framework::timestamp;

    /// Errors
    const E_ESCROW_NOT_EXISTS: u64 = 1;
    const E_UNAUTHORIZED: u64 = 2;
    const E_ESCROW_EXPIRED: u64 = 3;
    const E_ALREADY_CONFIRMED: u64 = 4;
    const E_INSUFFICIENT_FUNDS: u64 = 5;

    /// Trade status
    const PENDING: u8 = 0;
    const CONFIRMED: u8 = 1;
    const DISPUTED: u8 = 2;
    const COMPLETED: u8 = 3;
    const CANCELLED: u8 = 4;

    /// Escrow trade structure
    struct EscrowTrade has key {
        id: String,
        seller: address,
        buyer: address,
        token_name: String,
        token_amount: u64,
        price_per_token: u64,
        total_value: u64,
        seller_deposit: Coin<AptosCoin>,
        buyer_payment: Coin<AptosCoin>,
        seller_confirmed: bool,
        buyer_confirmed: bool,
        status: u8,
        expiry_time: u64,
        created_at: u64,
    }

    /// Trade events
    struct TradeCreatedEvent has drop, store {
        trade_id: String,
        seller: address,
        buyer: address,
        token_name: String,
        token_amount: u64,
        total_value: u64,
    }

    struct TradeCompletedEvent has drop, store {
        trade_id: String,
        seller: address,
        buyer: address,
    }

    struct EscrowEvents has key {
        trade_created_events: EventHandle<TradeCreatedEvent>,
        trade_completed_events: EventHandle<TradeCompletedEvent>,
    }

    /// Initialize escrow system
    public entry fun initialize(account: &signer) {
        let account_addr = signer::address_of(account);
        
        if (!exists<EscrowEvents>(account_addr)) {
            move_to(account, EscrowEvents {
                trade_created_events: account::new_event_handle<TradeCreatedEvent>(account),
                trade_completed_events: account::new_event_handle<TradeCompletedEvent>(account),
            });
        };
    }

    /// Create new escrow trade
    public entry fun create_trade(
        seller: &signer,
        buyer_address: address,
        trade_id: String,
        token_name: String,
        token_amount: u64,
        price_per_token: u64,
    ) acquires EscrowEvents {
        let seller_addr = signer::address_of(seller);
        let total_value = token_amount * price_per_token;
        
        // Create escrow account for this trade
        let resource_account = account::create_resource_account(seller, *string::bytes(&trade_id));
        let resource_signer = account::create_signer_with_capability(&resource_account);
        
        // Seller deposits tokens (represented as APT for simplicity in MVP)
        let seller_deposit = coin::withdraw<AptosCoin>(seller, token_amount);
        
        let trade = EscrowTrade {
            id: trade_id,
            seller: seller_addr,
            buyer: buyer_address,
            token_name,
            token_amount,
            price_per_token,
            total_value,
            seller_deposit,
            buyer_payment: coin::zero<AptosCoin>(),
            seller_confirmed: false,
            buyer_confirmed: false,
            status: PENDING,
            expiry_time: timestamp::now_seconds() + 86400, // 24 hours
            created_at: timestamp::now_seconds(),
        };

        move_to(&resource_signer, trade);

        // Emit event
        if (exists<EscrowEvents>(seller_addr)) {
            let events = borrow_global_mut<EscrowEvents>(seller_addr);
            event::emit_event(&mut events.trade_created_events, TradeCreatedEvent {
                trade_id,
                seller: seller_addr,
                buyer: buyer_address,
                token_name,
                token_amount,
                total_value,
            });
        };
    }

    /// Buyer deposits payment
    public entry fun deposit_payment(
        buyer: &signer,
        trade_address: address,
    ) acquires EscrowTrade {
        let buyer_addr = signer::address_of(buyer);
        assert!(exists<EscrowTrade>(trade_address), E_ESCROW_NOT_EXISTS);
        
        let trade = borrow_global_mut<EscrowTrade>(trade_address);
        assert!(trade.buyer == buyer_addr, E_UNAUTHORIZED);
        assert!(trade.status == PENDING, E_ALREADY_CONFIRMED);
        assert!(timestamp::now_seconds() < trade.expiry_time, E_ESCROW_EXPIRED);

        // Deposit payment
        let payment = coin::withdraw<AptosCoin>(buyer, trade.total_value);
        coin::merge(&mut trade.buyer_payment, payment);
    }

    /// Confirm trade completion
    public entry fun confirm_trade(
        account: &signer,
        trade_address: address,
    ) acquires EscrowTrade, EscrowEvents {
        let account_addr = signer::address_of(account);
        assert!(exists<EscrowTrade>(trade_address), E_ESCROW_NOT_EXISTS);
        
        let trade = borrow_global_mut<EscrowTrade>(trade_address);
        assert!(account_addr == trade.seller || account_addr == trade.buyer, E_UNAUTHORIZED);
        assert!(trade.status == PENDING, E_ALREADY_CONFIRMED);

        if (account_addr == trade.seller) {
            trade.seller_confirmed = true;
        } else {
            trade.buyer_confirmed = true;
        };

        // If both confirmed, complete the trade
        if (trade.seller_confirmed && trade.buyer_confirmed) {
            trade.status = COMPLETED;
            
            // Transfer funds
            let seller_deposit = coin::extract_all(&mut trade.seller_deposit);
            let buyer_payment = coin::extract_all(&mut trade.buyer_payment);
            
            // Seller gets the payment
            coin::deposit(trade.seller, buyer_payment);
            // Buyer gets the tokens
            coin::deposit(trade.buyer, seller_deposit);

            // Emit completion event
            if (exists<EscrowEvents>(trade.seller)) {
                let events = borrow_global_mut<EscrowEvents>(trade.seller);
                event::emit_event(&mut events.trade_completed_events, TradeCompletedEvent {
                    trade_id: trade.id,
                    seller: trade.seller,
                    buyer: trade.buyer,
                });
            };
        };
    }

    /// Cancel trade (only if not confirmed by both parties)
    public entry fun cancel_trade(
        account: &signer,
        trade_address: address,
    ) acquires EscrowTrade {
        let account_addr = signer::address_of(account);
        assert!(exists<EscrowTrade>(trade_address), E_ESCROW_NOT_EXISTS);
        
        let trade = borrow_global_mut<EscrowTrade>(trade_address);
        assert!(account_addr == trade.seller || account_addr == trade.buyer, E_UNAUTHORIZED);
        assert!(trade.status == PENDING, E_ALREADY_CONFIRMED);

        trade.status = CANCELLED;

        // Return deposits
        let seller_deposit = coin::extract_all(&mut trade.seller_deposit);
        let buyer_payment = coin::extract_all(&mut trade.buyer_payment);
        
        coin::deposit(trade.seller, seller_deposit);
        coin::deposit(trade.buyer, buyer_payment);
    }

    /// Get trade info (view function)
    #[view]
    public fun get_trade_info(trade_address: address): (String, address, address, String, u64, u64, u8, bool, bool) acquires EscrowTrade {
        assert!(exists<EscrowTrade>(trade_address), E_ESCROW_NOT_EXISTS);
        let trade = borrow_global<EscrowTrade>(trade_address);
        (
            trade.id,
            trade.seller,
            trade.buyer,
            trade.token_name,
            trade.token_amount,
            trade.total_value,
            trade.status,
            trade.seller_confirmed,
            trade.buyer_confirmed
        )
    }
} 