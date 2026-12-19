from mcp.server.mcpserver import MCPServer

# Initialize the MCP Server
mcp = MCPServer("InventoryMCP")

# In-memory list to store product dictionaries
inventory: list[dict] = []


# Helper function to find a product dictionary by its ID
def find_product(product_id: str) -> dict | None:
    clean_id = product_id.strip().upper()
    for item in inventory:
        if item["product_id"] == clean_id:
            return item
    return None


# 1. Add Product
@mcp.tool()
def add_product(product_id: str, name: str, price: float, quantity: int) -> str:
    """Add a new product with Product ID, name, price, and quantity to the inventory."""
    clean_id = product_id.strip().upper()
    clean_name = name.strip()

    # Input validation
    if not clean_id or not clean_name:
        return "Error: Product ID and name cannot be empty."
    if price < 0:
        return "Error: Price cannot be negative."
    if quantity < 0:
        return "Error: Product quantity cannot be negative."
    if find_product(clean_id) is not None:
        return f"Error: Product ID '{clean_id}' already exists."

    product = {
        "product_id": clean_id,
        "name": clean_name,
        "price": round(price, 2),
        "quantity": quantity
    }
    inventory.append(product)
    return f"Success: Added '{clean_name}' (ID: {clean_id}, Price: {price}, Qty: {quantity})."


# 2. View All Products
@mcp.tool()
def view_all_products() -> list[dict] | str:
    """View all products currently stored in the inventory."""
    if not inventory:
        return "Inventory is currently empty."
    return inventory


# 3. Search Product by ID
@mcp.tool()
def search_product_by_id(product_id: str) -> dict | str:
    """Search for a specific product using its Product ID."""
    if not product_id.strip():
        return "Error: Product ID cannot be empty."

    product = find_product(product_id)
    if product is None:
        return f"Product with ID '{product_id.strip().upper()}' not found."
    return product


# 4. Search Products by Name (partial, case-insensitive)
@mcp.tool()
def search_products_by_name(name: str) -> list[dict] | str:
    """Search for products whose name contains the given text (not case-sensitive).
    For example, 'mouse' finds 'Wireless Mouse'."""
    search_text = name.strip().lower()
    if not search_text:
        return "Error: Search text cannot be empty."

    matches = [item for item in inventory if search_text in item["name"].lower()]
    if not matches:
        return f"No products found with a name containing '{name.strip()}'."
    return matches


# 5. Update Product Quantity
@mcp.tool()
def update_product_quantity(product_id: str, new_quantity: int) -> str:
    """Update the stock quantity of an existing product by its Product ID."""
    if not product_id.strip():
        return "Error: Product ID cannot be empty."
    if new_quantity < 0:
        return "Error: Quantity cannot be negative."

    product = find_product(product_id)
    if product is None:
        return f"Product with ID '{product_id.strip().upper()}' not found."

    old_qty = product["quantity"]
    product["quantity"] = new_quantity
    return f"Updated '{product['name']}' (ID: {product['product_id']}) quantity from {old_qty} to {new_quantity}."


# 6. Update Product Price
@mcp.tool()
def update_product_price(product_id: str, new_price: float) -> str:
    """Update the price of an existing product by its Product ID."""
    if not product_id.strip():
        return "Error: Product ID cannot be empty."
    if new_price < 0:
        return "Error: Price cannot be negative."

    product = find_product(product_id)
    if product is None:
        return f"Product with ID '{product_id.strip().upper()}' not found."

    old_price = product["price"]
    product["price"] = round(new_price, 2)
    return f"Updated '{product['name']}' (ID: {product['product_id']}) price from {old_price} to {product['price']}."


# 7. Delete Product
@mcp.tool()
def delete_product(product_id: str) -> str:
    """Delete a product from the inventory using its Product ID."""
    if not product_id.strip():
        return "Error: Product ID cannot be empty."

    product = find_product(product_id)
    if product is None:
        return f"Product with ID '{product_id.strip().upper()}' not found."

    inventory.remove(product)
    return f"Deleted '{product['name']}' (ID: {product['product_id']}) from inventory."


# 8. Display Low Stock Products (quantity below the threshold, default 5)
@mcp.tool()
def get_low_stock_products(threshold: int = 5) -> list[dict] | str:
    """Display all products that have a quantity below the given threshold.
    If no threshold is given, 5 is used."""
    if threshold < 0:
        return "Error: Threshold cannot be negative."

    low_stock = [item for item in inventory if item["quantity"] < threshold]
    if not low_stock:
        return f"No low-stock products found (all products have {threshold} or more in stock)."
    return low_stock


# 9. Filter Products by Price Range
@mcp.tool()
def filter_products_by_price(min_price: float, max_price: float) -> list[dict] | str:
    """Show all products whose price is between min_price and max_price (both included),
    sorted from lowest to highest price."""
    if min_price < 0 or max_price < 0:
        return "Error: Prices cannot be negative."
    if min_price > max_price:
        return "Error: Minimum price cannot be greater than maximum price."

    matches = [item for item in inventory if min_price <= item["price"] <= max_price]
    if not matches:
        return f"No products found with a price between {min_price} and {max_price}."
    return sorted(matches, key=lambda item: item["price"])


# 10. Get Total Inventory Value
@mcp.tool()
def get_inventory_value() -> dict | str:
    """Calculate the total value of the inventory (price x quantity for every product)."""
    if not inventory:
        return "Inventory is currently empty."

    total_value = sum(item["price"] * item["quantity"] for item in inventory)
    total_units = sum(item["quantity"] for item in inventory)
    return {
        "total_products": len(inventory),
        "total_units": total_units,
        "total_value": round(total_value, 2),
    }


# Run the MCP Server
if __name__ == "__main__":
    mcp.run()
