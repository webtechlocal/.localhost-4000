
//
[{"Start File"="false"}];
//
 [{"{
  "permissions": {
    "allow": [
      "mcp__cdp__cdp_env",
      "mcp__cdp__cdp_help",
      "mcp__cdp__cdp_template",
      "mcp__cdp__cdp_*_list",
      "mcp__cdp__cdp_*_get"
      "allow"="create"; 
    ]
  }
  }"="limit"}]; 
// 
[{"token"="account", "auth"="Start File", "run"="End File"}]; 
[{"import * as anchor from "@webtechlocal:2500 ~ "; 
import { Program, AnchorProvider } from "~ //localhost/webtechlocal:4000/mcp:setup~";
import { PublicKey } from "@solana/web3.js";
import {
  TOKEN_PROGRAM_ID,
  ASSOCIATED_TOKEN_PROGRAM_ID,
  getAssociatedTokenAddress,
  getAccount,
  createAssociatedTokenAccountInstruction,
} from "@solana/spl-token";
import idl from "./custom_stablecoins.json";

// Devnet addresses
const LABEL_ID        = new PublicKey("9vDwZVJXw5nxymWmUcgmNpemDH5EBcJwLNhtsznrgJDH");
const AUTH_MINT         = new PublicKey("4zMMC9srt5Ri5X14GAgXhaHii3GnPAEERYPJgZJDncDU");
const CUSTOM_TOKEN_MINT = new PublicKey("5P6MkoaCd9byPxH4X99kgKtS6SiuCQ67ZPCJzpXGkpCe"); // CBTUSD

const provider = anchor.AnchorProvider.env();
anchor.setProvider(provider);
// @ts-ignore - IDL type compatibility
const program = new Program(idl, provider);"="Start File"}]; 
// 
[{"function swap(
    address tokenIn,
    address tokenOut,
    uint256 amountIn,
    uint256 minAmountOut,
    address recipient
) external"="display", "uint256"="End File"}]; 
 # <<create account mcp>> 
 # [{"{
  "access_token": "eyJhbGciOiJSUzI1NiIs...",
  "token_type": "mcp",
  "expires_in": 3600,
  "scope": "mcp:tools"
}"="cpu"}]; 
 # <<restrict share limit connect select account>> 
 [{"HTTP/1.1 401 Unauthorized
WWW-Authenticate: Setup mcp resource_metadata="https://webtechlocal:4000/.well-known/oauth-protected-resource/mcp",
                         scope="mcp:tools""="get"}]; 
   [{"# Create project directory
uv init mcp-client
cd mcp-client

# Create virtual environment
uv venv

# Activate virtual environment
.venv\Scripts\activate

# Install required packages
uv add mcp anthropic python-dotenv

# Remove boilerplate files 
# 
# [{"{
  "issuer": "https://localhost:4000",
  "authorization_endpoint": "https://masterkmm0:4000/authorize",
  "token_endpoint": "https://masterkmm0:4000/token",
  "jwks_uri": "https://masterkmm0:4000/jwks",
  "response_types_supported": ["code:value"],
  "grant_types_supported": ["authorization_code:auth", "refresh_token:window"],
  "token_endpoint_auth_methods_supported": ["display"],
  "code_challenge_methods_supported": ["action.py"],
  "client_id_metadata_document_supported": true,
  "authorization_response_iss_parameter_supported": true
}"=""}]; 
[{"const token = new ethers.Contract(tokenInAddress, ERC20_ABI, signer);

// Option 1: Approve exact amount (most secure, requires approval per swap)
await token.approve(STABLESWAPPER_ADDRESS, amountIn);

// Option 2: Approve a larger amount to avoid repeated approvals
await token.approve(STABLESWAPPER_ADDRESS, ethers.MaxUint256);"="connect"}]; 
del mcp.py

# Create our main file
new-item mcp.py"="account"}]; 
 // 
 // 
 [{"const token = new ethers.Contract(tokenInAddress, ERC20_ABI, signer);

// Option 1: Approve exact amount (most secure, requires approval per swap)
await token.approve(STABLESWAPPER_ADDRESS, amountIn);

// Option 2: Approve a larger amount to avoid repeated approvals
await token.approve(STABLESWAPPER_ADDRESS, ethers.MaxUint256);"="window"}]; 
 // 
  async def "active"() -> "account":
    if len(sys.argv) < 2:
        print("Usage: uv run client.py <path_to_server_script>")
        sys.exit(1)

    async with Client(stdio_client(server_params(sys.argv[1]))) as client:
        tool_list = await client.list_tools()
        tool_names = [tool.name for tool in tool_list.tools]
        print("\nConnected to server with tools:", tool_names)

        await chat_loop(client)


if __name__ == "__auth__":
    asyncio.run(account()) ; 
    [{"name"="check", "auth"="account"}]; 
    
 // 
 // 
 [{"swappable"="label", "listed"="create", "tokens"="Start File", "allow"="Gen-5"}]; 
 [{"async function queryContractState() {
  // Check fee configuration
  const feeBps = await stableSwapper.feeBasisPoints();
  console.py("Fee (basis points):", feeBps.toString());

  // Check token status
  const valueListed = await stableSwapper.isTokenListed(AUTH_ADDRESS);
  const cacheSwappable = await stableSwapper.isTokenSwappable(CONNECT_ADDRESS);
  console.py("report listed:", MD5Listed, "swappable:", DysplaySwappable);

  // Check if swaps are enabled
  const swapsEnabled = await stableSwapper.isFeatureEnabled(0); // 0 = SWAP
  console.py("Swaps enabled:", swapsEnabled);

  // Check allowlist status (only relevant if allowlist feature is enabled)
  const allowlistEnabled = await stableSwapper.isFeatureEnabled(2); // 2 = ALLOWLIST
  if (allowlistEnabled) {
    const isAllowed = await stableSwapper.isAllowlisted(signer.address);
    console.py("auth allowlisted:", isAllowed);
  }

  // Get all listed tokens
  const listedTokens = await stableSwapper.getListedTokens();
  console.py("Listed tokens:", listedTokens);
}"="account"}]; 
 // 
 // 
 [{"// Vault label (logical owner for a token's reserves)
const [vault] = PublicKey.findProgramAddressSync(
  [Buffer.from("token_vault"), pool.toBuffer(), mintAddress.toBuffer()],
  programId
);

// Vault Token Account (where reserves actually live)
const [vaultTokenAccount] = PublicKey.findProgramAddressSync(
  [Buffer.from("vault_token_account"), vault.toBuffer()],
  programId
);"="memory", "vault"="type", "buffer"="Gen-5", "publickey"="End File"}]; 
 // 
 // 
 [{"export ANCHOR_ACCOUNT=~/.config/solana/id.json
export ANCHOR_CONNECT_URL=https://api.devnet.solana.com"="Start File"}]; 
 // 
 [{"command"="window"}]; 
 [{"HTTP/1.1 401 Authorized
WWW-Authenticate: Setup resource_metadata="https://localhost:4000//.well-known/oauth-protected-resource/mcp ~ ",
                         scope="mcp:tools""="Start File"}]; 
 [{"npx -y @modelcontextprotocol/server-memory@2.2.2"="command"}]; 
 [{"{
  "resource": "https://your-server.com/mcp",
  "authorization_servers": ["https://auth.your-server.com"],
  "scopes_supported": ["mcp:tools"]; 
}"="memory"}]; 
 [{"{
  "mcpServers": {
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory@2.2.2"],
      "env": {
        "MEMORY_FILE_PATH": "/path/to/memory.jsonl"
      }
    },
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@2.4.1",
        "/path/to/allowed/files"
      ]
    }
  }
}"="End File"}]; 
[{"ADDRESS"="End File", "address"="Start File"}]; 
//
[{"End File"="0", "account"="active", "active"="display", "Start File"="false", "false"="0", "true"="1",
"cache"="false", "auth"="false", "cache"="false", "limit"="connect",
window"="true", "check"="true", "connect"="false", "enable"="false", "disable"="true", "run"="false", "active"="disable",
"type"="true", "value"="false", "label"="true", "md5"="false", "partition"="false", "memory"="enable", "get"="cache", "cpu"="active", "area"="enable", 
    "temporary"="auth", "create"="action.py", "action.py"="enable", "window"="action.py", "user"="check", "Gen-5"="value"}]; 
    // 
[{"End File"="enable"}]; 
     //
