def format_weather(data:dict)->str:

	output = (
		"\n Weather Report\n"
		"=========================\n"
		f" Location: {data['city']},{data['country']}\n"
		f" Temperature: {data['temperature']}°C\n"
		f" Humidity: {data['humidity']}%\n"
		f" Condition: {data['description']}\n"
		"========================="
		)

	return output