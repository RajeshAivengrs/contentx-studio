"""
Content X AI Studio - Payment Backend
Stripe integration for subscription billing
"""

import asyncio
import json
import logging
import os
import time
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
try:
    import stripe
    STRIPE_AVAILABLE = True
except ImportError:
    STRIPE_AVAILABLE = False
    stripe = None

logger = logging.getLogger(__name__)

class PaymentBackend:
    def __init__(self):
        # Stripe configuration
        self.stripe_secret_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_demo_key")
        self.stripe_publishable_key = os.getenv("STRIPE_PUBLISHABLE_KEY", "pk_test_demo_key")
        self.webhook_secret = os.getenv("STRIPE_WEBHOOK_SECRET", "whsec_demo_secret")
        
        # Initialize Stripe
        if STRIPE_AVAILABLE:
            stripe.api_key = self.stripe_secret_key
        
        # Subscription plans mapping
        self.subscription_plans = {
            "script_starter": {
                "stripe_price_id": "price_script_starter",
                "amount": 2900,  # $29.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Script Starter"
            },
            "script_professional": {
                "stripe_price_id": "price_script_pro",
                "amount": 7900,  # $79.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Script Professional"
            },
            "script_enterprise": {
                "stripe_price_id": "price_script_enterprise",
                "amount": 19900,  # $199.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Script Enterprise"
            },
            "content_creator": {
                "stripe_price_id": "price_content_creator",
                "amount": 4900,  # $49.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Content Creator"
            },
            "content_professional": {
                "stripe_price_id": "price_content_pro",
                "amount": 12900,  # $129.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Content Professional"
            },
            "content_enterprise": {
                "stripe_price_id": "price_content_enterprise",
                "amount": 29900,  # $299.00 in cents
                "currency": "usd",
                "interval": "month",
                "name": "Content Enterprise"
            }
        }
        
        # Customer and subscription tracking
        self.customers = {}
        self.subscriptions = {}
        self.payment_intents = {}
    
    async def create_customer(self, email: str, name: str, user_id: str) -> Dict[str, Any]:
        """Create a Stripe customer"""
        try:
            # In production, this would create a real Stripe customer
            customer_id = f"cus_{user_id}_{int(time.time())}"
            
            # Store customer data
            self.customers[customer_id] = {
                "id": customer_id,
                "email": email,
                "name": name,
                "user_id": user_id,
                "created_at": datetime.now(timezone.utc).isoformat(),
                "subscription_status": "inactive"
            }
            
            logger.info(f"Created customer {customer_id} for user {user_id}")
            
            return {
                "status": "success",
                "customer_id": customer_id,
                "email": email,
                "name": name,
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            
        except Exception as e:
            logger.error(f"Error creating customer: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def create_subscription(self, customer_id: str, plan_id: str, 
                                payment_method_id: str) -> Dict[str, Any]:
        """Create a Stripe subscription"""
        try:
            if plan_id not in self.subscription_plans:
                return {
                    "status": "error",
                    "error": "Invalid plan ID"
                }
            
            plan = self.subscription_plans[plan_id]
            subscription_id = f"sub_{customer_id}_{int(time.time())}"
            
            # Create subscription
            subscription = {
                "id": subscription_id,
                "customer_id": customer_id,
                "plan_id": plan_id,
                "status": "active",
                "current_period_start": datetime.now(timezone.utc).isoformat(),
                "current_period_end": (datetime.now(timezone.utc).replace(day=1) + 
                                     timedelta(days=32)).replace(day=1).isoformat(),
                "amount": plan["amount"],
                "currency": plan["currency"],
                "interval": plan["interval"],
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            
            # Store subscription
            self.subscriptions[subscription_id] = subscription
            
            # Update customer status
            if customer_id in self.customers:
                self.customers[customer_id]["subscription_status"] = "active"
                self.customers[customer_id]["current_subscription"] = subscription_id
            
            logger.info(f"Created subscription {subscription_id} for customer {customer_id}")
            
            return {
                "status": "success",
                "subscription_id": subscription_id,
                "plan": plan["name"],
                "amount": plan["amount"],
                "currency": plan["currency"],
                "status": "active",
                "current_period_end": subscription["current_period_end"]
            }
            
        except Exception as e:
            logger.error(f"Error creating subscription: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def create_payment_intent(self, amount: int, currency: str, 
                                  customer_id: str, plan_id: str) -> Dict[str, Any]:
        """Create a Stripe payment intent"""
        try:
            payment_intent_id = f"pi_{customer_id}_{int(time.time())}"
            
            # Create payment intent
            payment_intent = {
                "id": payment_intent_id,
                "amount": amount,
                "currency": currency,
                "customer_id": customer_id,
                "plan_id": plan_id,
                "status": "requires_payment_method",
                "created_at": datetime.now(timezone.utc).isoformat()
            }
            
            # Store payment intent
            self.payment_intents[payment_intent_id] = payment_intent
            
            logger.info(f"Created payment intent {payment_intent_id}")
            
            return {
                "status": "success",
                "payment_intent_id": payment_intent_id,
                "client_secret": f"pi_{payment_intent_id}_secret",
                "amount": amount,
                "currency": currency,
                "status": "requires_payment_method"
            }
            
        except Exception as e:
            logger.error(f"Error creating payment intent: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def confirm_payment(self, payment_intent_id: str, 
                            payment_method_id: str) -> Dict[str, Any]:
        """Confirm a payment intent"""
        try:
            if payment_intent_id not in self.payment_intents:
                return {
                    "status": "error",
                    "error": "Payment intent not found"
                }
            
            payment_intent = self.payment_intents[payment_intent_id]
            
            # Simulate payment confirmation
            payment_intent["status"] = "succeeded"
            payment_intent["payment_method_id"] = payment_method_id
            payment_intent["confirmed_at"] = datetime.now(timezone.utc).isoformat()
            
            logger.info(f"Confirmed payment {payment_intent_id}")
            
            return {
                "status": "success",
                "payment_intent_id": payment_intent_id,
                "status": "succeeded",
                "confirmed_at": payment_intent["confirmed_at"]
            }
            
        except Exception as e:
            logger.error(f"Error confirming payment: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def cancel_subscription(self, subscription_id: str) -> Dict[str, Any]:
        """Cancel a subscription"""
        try:
            if subscription_id not in self.subscriptions:
                return {
                    "status": "error",
                    "error": "Subscription not found"
                }
            
            subscription = self.subscriptions[subscription_id]
            subscription["status"] = "canceled"
            subscription["canceled_at"] = datetime.now(timezone.utc).isoformat()
            
            # Update customer status
            customer_id = subscription["customer_id"]
            if customer_id in self.customers:
                self.customers[customer_id]["subscription_status"] = "canceled"
            
            logger.info(f"Canceled subscription {subscription_id}")
            
            return {
                "status": "success",
                "subscription_id": subscription_id,
                "status": "canceled",
                "canceled_at": subscription["canceled_at"]
            }
            
        except Exception as e:
            logger.error(f"Error canceling subscription: {e}")
            return {
                "status": "error",
                "error": str(e)
            }
    
    def get_customer_subscription(self, customer_id: str) -> Optional[Dict[str, Any]]:
        """Get customer's current subscription"""
        if customer_id not in self.customers:
            return None
        
        customer = self.customers[customer_id]
        if "current_subscription" not in customer:
            return None
        
        subscription_id = customer["current_subscription"]
        if subscription_id not in self.subscriptions:
            return None
        
        return self.subscriptions[subscription_id]
    
    def get_subscription_plans(self) -> Dict[str, Any]:
        """Get available subscription plans"""
        return {
            "plans": self.subscription_plans,
            "publishable_key": self.stripe_publishable_key,
            "currency": "usd"
        }
    
    def get_payment_history(self, customer_id: str) -> List[Dict[str, Any]]:
        """Get customer's payment history"""
        payments = []
        for payment_intent in self.payment_intents.values():
            if payment_intent["customer_id"] == customer_id:
                payments.append(payment_intent)
        
        return sorted(payments, key=lambda x: x["created_at"], reverse=True)

# Initialize payment backend
payment_backend = PaymentBackend()
