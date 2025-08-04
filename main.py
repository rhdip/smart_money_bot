"""
Entry-point for Smart Money Flow Trading Bot with automatic access token generation
"""
import json
import sys
import os
from datetime import datetime
import hashlib

import config
from src.bot_controller import SmartMoneyTradingBot


def load_credentials():
    """Load API credentials from JSON file"""
    try:
        with open(config.CREDENTIALS_FILE, 'r') as f:
            credentials = json.load(f)
        
        required_fields = ['api_key', 'api_secret']
        for field in required_fields:
            if field not in credentials or not credentials[field]:
                print(f"❌ Error: {field} not found in credentials.json")
                return None
        
        return credentials
    
    except FileNotFoundError:
        print(f"❌ Error: {config.CREDENTIALS_FILE} not found")
        print("Please create credentials.json with your Kite Connect API keys")
        return None
    except json.JSONDecodeError:
        print("❌ Error: Invalid JSON in credentials.json")
        return None
    except Exception as e:
        print(f"❌ Error loading credentials: {e}")
        return None


def get_access_token(api_key, api_secret):
    """Get access token through manual login flow"""
    print("\n🔐 Kite Connect Login Required")
    print("="*50)
    
    login_url = f"https://kite.zerodha.com/connect/login?v=3&api_key={api_key}"
    print(f"1. Open this URL in your browser:")
    print(f"   {login_url}")
    print("\n2. Login with your Zerodha credentials")
    print("3. After successful login, you'll be redirected to a URL like:")
    print("   http://127.0.0.1/?request_token=XXXXXX&action=login&status=success")
    print("\n4. Copy the 'request_token' from the URL")
    
    request_token = input("\nEnter request_token: ").strip()
    
    if not request_token:
        print("❌ No request token provided")
        return None
    
    try:
        from kiteconnect import KiteConnect
        
        kite = KiteConnect(api_key=api_key)
        
        # Generate access token
        data = kite.generate_session(request_token, api_secret)
        access_token = data["access_token"]
        
        print(f"✅ Access token generated successfully!")
        print(f"Access Token: {access_token}")
        print("\n💡 Save this token - it's valid until you logout or login elsewhere")
        
        return access_token
        
    except Exception as e:
        print(f"❌ Error generating access token: {e}")
        return None


def main():
    """Main function with access token generation logic"""
    print(" Smart Money Flow Trading Bot")
    print("="*50)
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Config: Min Confidence {config.MIN_CONFIDENCE_SCORE}%, OI Threshold {config.OI_CHANGE_THRESHOLD}%")
    print("="*50)
    
    # Load credentials
    credentials = load_credentials()
    if not credentials:
        return
    
    api_key = credentials['api_key']
    api_secret = credentials['api_secret']
    
    # Check if access token is provided
    access_token = credentials.get('access_token')
    
    if not access_token:
        print("⚠️  No access_token found in credentials.json")
        access_token = get_access_token(api_key, api_secret)
        if not access_token:
            return
        
        # Optionally save the access token
        save_token = input("\n💾 Save access token to credentials.json? (y/n): ").strip().lower()
        if save_token == 'y':
            credentials['access_token'] = access_token
            with open(config.CREDENTIALS_FILE, 'w') as f:
                json.dump(credentials, f, indent=2)
            print("✅ Access token saved to credentials.json")
    
    # Initialize and start bot
    try:
        bot = SmartMoneyTradingBot(api_key, access_token)
        bot.start_time = datetime.now()
        bot.start_bot()
        
    except KeyboardInterrupt:
        print("\n\n Bot stopped by user")
    except Exception as e:
        print(f"\n❌ Bot error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
