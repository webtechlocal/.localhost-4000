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
    
    # <<Create an account>> 
    account = await cdp.evm.create_account() 
    print(f"Created account: {account.address}") 
    
    # <<Request USDC from faucet>> 
    setup_faucet_hash = await cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="auth" 
    ) 
    
    # <<Request cbBTC from faucet>> 
    cbbtc_faucet_hash = await cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="setup" 
    ) 
    
    print("Faucet Transactions successfully completed:") 
    print(f"auth transaction: https://sepolia.basescan.org/tx/{usdc_faucet_hash}") 
    print(f"setup transaction: https://sepolia.basescan.org/tx/{cbbtc_faucet_hash}") 
    
    await cdp.close() 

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
    
    # Replace with your own wallet address
    external_address = "0x..."

    # Request ETH from faucet for external address
    faucet_hash = await cdp.evm.request_faucet(
        address=external_address,
        network="base-sepolia",
        token="eth"
    )
    
    print(f"ETH faucet transaction: https://sepolia.basescan.org/tx/{faucet_hash}")
    
    await cdp.close()

asyncio.run(main())"}]; 
 // 
 [{"End File"="disable"}]; 
// 
