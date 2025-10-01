import aiohttp
import asyncio
import requests
from aiolimiter import AsyncLimiter

async def rate_limit_champs(champ):
    limiter = AsyncLimiter(20,1)
    async with limiter:
        async with aiohttp.ClientSession(headers = dict({'Content-Type':'application/json'})) as session:
            async with session.get(champ) as response:
                if response.status == 200:
                    data = await response.json()
                    return data['data']
                else:
                    return None
        
async def send_requests(dest:str):
    async with aiohttp.ClientSession(headers = dict({'Content-Type':'application/json'})) as session:
        
        async with session.get(dest) as response:     
            response.raise_for_status()
            data = await response.json()
            return data

async def get_version(dd:str):
    
    dd_version_url = dd + '/api/versions.json'
    eps = [dd_version_url,]
    tasks = [send_requests(url) for url in eps]
    dd_version = await asyncio.gather(*tasks, return_exceptions=True)
    dd_version = dd_version[0][0]
    return dd_version

async def get_champs(dd:str, vzn:str):
    
    language = 'en_US'
    champ_url = f'{dd}/cdn/{vzn}/data/{language}/champion.json'
    tasks = [send_requests(url) for url in [champ_url,]]
    champ_data = await asyncio.gather(*tasks, return_exceptions=True)
    champ_data = champ_data[0]['data']
    
    target_url = f'{dd}/cdn/{vzn}/data/{language}/champion/'
    champs = [rate_limit_champs(f'{target_url}{champ}.json') for champ in champ_data.keys()]
    champ_details = await asyncio.gather(*champs, return_exceptions=True)

    return champ_details

async def async_main():
    """I want to send authenticated, asynchronous API requests to the Riot API at a rate limit of 20 requests per second.
    """
    data_dragon = 'https://ddragon.leagueoflegends.com'
    
    #**********************************************
    #Do some magic to pull the version number from this file to insert in the dd_champs url
    #**********************************************
    version = await get_version(data_dragon)
    dd_champs = await get_champs(data_dragon, version)
    
    #await asyncio.gather()
    
def sync_main():
    language = 'en_US'
    data_dragon = 'https://ddragon.leagueoflegends.com'
    dd_version_url = data_dragon + '/api/versions.json'
    print('hello????')
    try:
        r = requests.get(url=dd_version_url)
        print('hello a third time')
        r.raise_for_status()
    except Exception as e:
        print('hello')
    else:
        print(r.status_code)
        print('hello again')


    #
if __name__ == '__main__':
    print('hello!!!')
    #sync_main()
    asyncio.run(async_main())
