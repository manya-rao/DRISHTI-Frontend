import app.config
from app.database import get_supabase_client

print("Testing energy_readings table...")

try:
    client = get_supabase_client()

    response = (
        client.table("energy_readings")
        .select("*")
        .execute()
    )

    print("\nEnergy connection successful!")
    print("Records retrieved:", len(response.data))
    print("Data:", response.data)

except Exception as error:
    print("\nEnergy test failed!")
    print("Error type:", type(error).__name__)
    print("Error details:", str(error))