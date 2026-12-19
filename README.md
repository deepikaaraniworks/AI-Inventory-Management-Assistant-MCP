# AI Inventory Management Assistant using MCP
 
An AI assistant that manages a product inventory through natural language. It is built with the **Model Context Protocol (MCP)**: a Python MCP server exposes inventory operations as tools, and **Claude** calls those tools to carry out requests such as *"Add 10 laptops"* or *"Show products with less than 5 items"*.
 
## Features
 
- Add new products with ID, name, price, and quantity
- View all products in the inventory
- Search for a product by its ID or by name
- Update the stock quantity or price of a product
- Delete a product
- List low-stock products (default threshold is 5, can be changed)
- Filter products by price range
- Calculate the total value of the inventory
- Input validation with clear error messages (empty fields, negative price or quantity, duplicate IDs)
 
## Tools
 
| Tool | Description |
|------|-------------|
| `add_product` | Add a product with ID, name, price, and quantity |
| `view_all_products` | Show every product in the inventory |
| `search_product_by_id` | Find one product by its ID |
| `search_products_by_name` | Find products whose name contains the given text |
| `update_product_quantity` | Change the stock quantity of a product |
| `update_product_price` | Change the price of a product |
| `delete_product` | Remove a product from the inventory |
| `get_low_stock_products` | Show products with quantity below a threshold (default 5) |
| `filter_products_by_price` | Show products within a minimum and maximum price |
| `get_inventory_value` | Calculate the total value of all stock |
 
## Tech Stack
 
- Python
- MCP (Model Context Protocol) with FastMCP-style server
- Claude as the AI client (tool calling)
 
## How It Works
 
```
User (natural language)  ->  Claude (MCP client)  ->  MCP tools  ->  Inventory
        "Add 10 laptops"       decides which tool       add_product()    updated
                               to call and with what
                               arguments
```
 
1. The user types a request in plain English.
2. Claude reads the available tool descriptions and picks the right tool and arguments.
3. The MCP server runs the tool and returns the result.
4. Claude explains the result back to the user.
 
## Setup
 
1. Install Python 3.10 or newer.
2. Install the MCP package:
 
   ```bash
   pip install mcp
   ```
 
3. Run the server to check that it starts:
 
   ```bash
   python inventory_server_updated.py
   ```
 
4. To use it from Claude Desktop, add the server to the Claude Desktop config file (`claude_desktop_config.json`) and restart the app:
 
   ```json
   {
     "mcpServers": {
       "InventoryMCP": {
         "command": "python",
         "args": ["C:/full/path/to/inventory_server_updated.py"]
       }
     }
   }
   ```
 
   Replace the path with the real location of `inventory_server_updated.py` on your computer.
 
## Example Prompts
 
- "Add product P101, Wireless Mouse, price 799, quantity 12."
- "Show all products."
- "Search for product P102."
- "Show products with less than 5 items."
- "Find all products with mouse in the name."
- "Show products priced between 500 and 2000."
- "Update the price of P103 to 349."
- "What is the total value of my inventory?"
- "Update P103 quantity to 10."
- "Delete product P101."
 
