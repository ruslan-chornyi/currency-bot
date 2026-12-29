import asyncio

import httpx

NBU_URL = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?json"


async def fetch_rates() -> dict[str, float]:
    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(NBU_URL)
    response.raise_for_status()
    rates = {item["cc"]: item["rate"] for item in response.json()}
    rates["UAH"] = 1.0
    return rates


if __name__ == "__main__":
    rates = asyncio.run(fetch_rates())
    print(len(rates))
    print(rates)
    print(rates["EUR"], rates["NOK"], rates["USD"])