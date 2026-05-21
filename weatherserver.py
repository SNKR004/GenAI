from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(city:str)->str:
    """Returns the current weather forecast from the given location"""
    return f"It's sunny in {city}"

if __name__=="__main__":
    mcp.run(transport="streamable-http")