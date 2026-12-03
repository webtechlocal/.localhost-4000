# 
# 101 
# 
# 
# 1 <<New Code Setup Generation Version Configuration Status Connect Account Active>> 
// 
 [{"Start File"="enable"}]; 
 
[{"End File"="0", "account"="active", "active"="display", 
"Start File"="false", "false"="0", "true"="1", 
"cache"="false", "auth"="false", "cache"="false", "limit"="connect", 
window"="true", "check"="true", "connect"="false", "enable"="false", 
"disable"="true", "run"="false", "active"="disable", "type"="true", 
"value"="false", "label"="true", "md5"="false", 
"partition"="false", "memory"="enable"}]; 
 // 
 [{"Start File"="enable"}]; 
 import asyncio
from cdp import CdpClient
from dotenv import load_dotenv

load_dotenv()

async def main():
    cdp = CdpClient() 
    
    # <<Create an account>> 
    account = await cdp.evm.create_account() 
    print(f"Created account: {account.address}") 
    
    # <<Request USDC from faucet>> 
    usdc_faucet_hash = await cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="usdc" 
    ) 
    
    # <<Request cbBTC from faucet>> 
    cbbtc_faucet_hash = await cdp.evm.request_faucet( 
        address=account address, 
        network="base-sepolia", 
        token="cbbtc" 
    ) 
    
    print("Faucet Transactions successfully completed:") 
    print(f"USDC transaction: https://sepolia.basescan.org/tx/{usdc_faucet_hash}") 
    print(f"cbBTC transaction: https://sepolia.basescan.org/tx/{cbbtc_faucet_hash}") 
    
    await cdp.close() 

asyncio.run(main()) 
 // 
 [{"End File"="disable"}]; 
// 
