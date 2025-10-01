import aiohttp
import asyncio

    
async def main():
    """
    Using this to learn how to handle auth with async HTTP requests.

    Common Auth Methods:
    -OAuth2
        https://api.authorization-server.com/authorize
            ?response_type=code
            &client_id=123
            &redirect_uri=https://your-web-app.com/redirect
            &scope=photos
            &state=1234-zyxa-9134-wpst

            Authorize - Client to Web Server to Auth Server to Client with Auth Code
                -Response Type
                -Client ID
                -Redirect URI
                    -Contains:
                        -URL
                        -Parameters:
                            -Code
                            -State
                -Scope
                -State

            Fetch Access Token - Client with Auth Code to Web Server to Auth Server to Client with Access token
                -Grant Type
                -Code
                -Redirect URI
                -Client ID
                -Client Secret

            Obtain User Info - Client with Access Token to Web Server to Resource Server to Web Server to Client

    -NTLM/Kerberos
    -SAML
    -OpenID
    -LDAP
    """
    pass

if __name__ == 'main':
    asyncio.run(main())