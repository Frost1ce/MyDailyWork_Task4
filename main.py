from services.weather_service import WeatherService
from utils.formatter import format_weather

def main():

	print("\n Welcome to Weather Forecast Console-Based Application.")

	while True:

		city=input("\n Enter City name (or type 'exit' to quit): ").strip()

		if city.lower() =="exit":
			print("\n GoodBye...")
			break

		try:
			data = WeatherService.fetch_weather(city)
			formatted = format_weather(data)
			print(formatted)

		except Exception as e:
			print(f"\n Error: {e}")

		#Ask user if they want to continue.
		while True:
			choice = input("\n Do you want to check another city.(y/n): ").strip().lower()

			if choice == "y":
				break

			elif choice =="n":
				print("\n Exiting Program...")
				return

			else:
				print(" Invalid choice, Plese enter 'y' or 'n' only.")


if __name__=="__main__":
	main()