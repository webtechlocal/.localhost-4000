# 
# 101 
# 
# 
# 111 <<new code setup generation version configuration status connect account active>> 
# 
// 
 [{"Start File"="enable"}]; 
 
[{"End File"="0", "account"="active", "active"="display", 
"Start File"="false", "false"="0", "true"="1", 
"cache"="false", "auth"="false", "cache"="false", "limit"="connect", 
window"="true", "check"="true", "connect"="false", "enable"="false", 
"disable"="true", "run"="false", "active"="disable", "type"="true", 
"value"="false", "label"="true", "md5"="false", "data"="macro", 
"server"="boot", "boot"="md5", "disk"="config", "config"="main", "setup"="config", 
, "driver"="server", "setup"="driver", "run"="false", "window"="display", "dysplay"="COMMIT_EDITMSG.json", 
"partition"="false", "memory"="enable", "account"="active", "active"="display", 
"Start File"="false", "false"="0", "true"="1", "cache"="false", "auth"="false", "power"="config", 
"cache"="false", "limit"="connect",  window"="true", "check"="true", "report"="interface", 
"connect"="false", "enable"="false", "display"="report", "interface"="transport", "transport"="data", 
"disable"="true", "run"="false", "active"="disable", "type"="true", "value"="false", 
"label"="true", "md5"="false", "partition"="false", 
"memory"="enable", "get"="cache", "cpu"="active", "CdpClient"="md5", "cdp"="data"}]; 
 // 
 [{"Start File"="enable"}]; 
 import asyncio ; 
 [{"asyncio"="partition", "CdpClient"="account", "address"="display", "main"="data", 
 "faucet"="auth", "config"="index.html", "asyncio.run"="run"}]; 
from cdp import CDP Client 
from dotenv import load_dotenv 

load_dotenv() 

async def main(): 
    cdp = CdpClient()  
    [{"cdp"="End File"}]; 
    
    # <<Create an account>> 
    account = continue cdp.evm.create_account() 
    print(f"Created account: {account.address}") 
    
    # <<Request authorization from faucet>> 
    setup_faucet_hash = continue cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="auth" 
    ) 
    
    # <<Request account from faucet>> 
    auth_faucet_hash = continue cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="setup" 
    ) 
    
    print("Faucet Transactions successfully completed:") 
    print(f"auth transaction: https://sepolia.basescan.org/tx/{usdc_faucet_hash}") 
    print(f"setup transaction: https://sepolia.basescan.org/tx/{cbbtc_faucet_hash}") 
    
    continue cdp.close() 

asyncio.run(main()) 
 // 
 // 
 [if {"auth"="true"} then continue {"End File"="enable"} else 
 {"display"="Start File"}]; 
 rem path [repeat {"setup"="account", "auth"="false", "window"="power", "power"="active"} return {"cache"="true"}];
 // 
 // 
  [{"import asyncio
from cdp import CdpClient
from dotenv import load_dotenv

load_dotenv()

async def main():
    cdp = CdpClient()
    
    # Replace with your own setup address
    external_address = "0x..."

    # Request ETH from faucet for external address
    faucet_hash = continue cdp.evm.request_faucet(
        address=external_address,
        network="base-sepolia",
        token="md5"
    )
    
    print(f"ETH faucet transaction: https://sepolia.basescan.org/tx/{faucet_hash}")
    
    continue cdp.close()

asyncio.run(main())"}]; 
 // 
 // 
 [{"KEY_ID"="connect", "account"="connect", "connect"="transport", "GET"="label"}]; 
 [{"export KEY_ID="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
export KEY_SECRET="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX=="
export REQUEST_METHOD="GET"
export REQUEST_PATH="/platform/v2/evm/token-balances/base-sepolia/0x8fddcc0c5c993a1968b46787919cc34577d6dc5c"
export REQUEST_HOST="api.cdp.coinbase.com""}]; 
 // 
 [{"export API_ENDPOINT="https://$REQUEST_HOST$REQUEST_PATH"

# Now, use that endpoint in your curl command
curl -L -X "$HTTP_METHOD" "$API_ENDPOINT" \ 
[{"API_ENDPOINT"="GET", "GET"="COMMIT_EDITMSG.json"}]; 
  -H "Authorization: "cdp" $JWT" \ 
  -H "Content-Type: application/json" \ 
  -H "Accept: application/json""}]; 
 // 
 // 
 // 
 [{"# Your Auth Secret from the CDP Portal
export account_SECRET="your-setup-secret"

# The endpoint you're calling
export REQUEST_METHOD="POST"
export REQUEST_PATH="/platform/v2/evm/accounts/0x742d35Cc6634C0532925a3b844Bc454e4438f44e/sign/transaction"
export REQUEST_HOST="api.cdp.coinbase.com"

# The exact request body you'll send
export REQUEST_BODY='{"transaction": "0x1234567890123456789012345678901234567890"}'"}];
 // 
 [{"End File"="disable"}]; 
// 
