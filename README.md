<h1>🌦️ Weather Data REST API Using Flask and ECAD Dataset</h1>

This project is a complete Weather Information System built using Flask, REST API principles, and the ECAD (European Climate Assessment & Dataset) climate dataset.
It provides an API-driven backend capable of serving structured weather data for different dates, years, and station IDs, and a simple HTML-based frontend interface that fetches and displays data from the API.

The primary goal of this project is to demonstrate how raw climate data from a CSV file can be converted into a fully functional REST API service, which can then be consumed by a frontend webpage or external applications. The system supports multiple URL patterns, enabling flexible data retrieval and easy integration.

<h3>📘 Project Description (In Detailed)</h3>

This project centers around converting a real-world dataset (ECAD weather dataset) into a clean, searchable, and accessible REST API. The ECAD dataset contains long-term records of climate observations such as temperature, humidity, rainfall, wind speed, and other meteorological values.

The backend is designed using Flask, a lightweight and powerful Python web framework. Flask handles routing, request processing, and JSON response generation. Pandas is used internally to load the ECAD CSV file, clean the data, and filter rows based on user inputs such as date or station ID. This combination allows the API to return accurate and efficient results even for large datasets.

The project provides multiple URL formats to fetch data. These patterns allow users to retrieve weather details in different ways, such as by entering a specific date in YYYYMMDD format, requesting data for an entire year, or passing both station ID and date together. Each URL pattern triggers a different route in Flask and runs a filtering operation on the dataset.

One of the key strengths of this system is its modular structure. The Flask routes are cleanly separated, the dataset is loaded only once for performance, and data is returned in a well-structured JSON format that can be easily consumed by websites, mobile apps, or external APIs. This makes the API extensible and scalable for future enhancements.

In addition to the backend, the project includes a basic HTML webpage that acts as a simple user interface. The webpage sends HTTP GET requests to the API using JavaScript or Python's requests module to retrieve weather information. The returned JSON data is then displayed in a readable format on the page. This demonstrates how a frontend can communicate with an API and update content dynamically.

Since the project is built around the ECAD dataset, the API behaves as a real-world climate API where users can query specific dates and obtain weather parameters recorded on that day. This approach helps students and developers understand how public weather services like OpenWeatherMap or NOAA structure their APIs and datasets.

Overall, the project serves as a strong example of combining REST API architecture, dataset handling, Flask routing, and frontend integration, making it a complete end-to-end web application for weather data retrieval.

<h2>What This Project Solves</h2>

Converts messy CSV climate data into clean JSON responses

Demonstrates REST principles through structured URLs and responses

Teaches how to build an API from scratch using Flask

Shows the use of Pandas for real-time filtering

Connects backend API with HTML frontend

Helps understand how weather APIs work internally

Provides reusable patterns for future APIs

<br>
<br>
<br>


<h2>🔗 URL Pattern Description</h2>

This API provides multiple structured URL patterns to allow flexible retrieval of weather information from the ECAD dataset. Each URL pattern corresponds to a specific type of query and is designed according to REST API best practices. The patterns support accessing weather records for individual stations, particular dates, full yearly data, and complete station histories.

<h4>1. One Station for One Specific Date</h4>

This URL pattern is designed to fetch the weather information recorded by a particular station on a specific date. It accepts two dynamic parameters: the station identifier and the date value. When this pattern is accessed, the backend filters the dataset using both parameters, ensuring that the returned output represents the exact weather reading associated with that station on that date. This pattern is typically used when precise, day-specific information is required.

<h4>2. One Station for All Available Dates</h4>

This pattern is used to retrieve the full set of weather entries associated with a particular station across the entire dataset, regardless of year or date. It only requires the station identifier as input. When accessed, the API returns all records linked to the station, allowing users to analyze long-term or complete weather history for that location. This URL format is useful for station-level climate analysis and time-series studies.

<h4>3. One Station for One Entire Year</h4>

This pattern enables users to obtain weather information for a specific station over the course of an entire year. It requires two parameters: the station identifier and the year value. The backend processes this request by filtering the dataset to include all rows where the recorded date corresponds to the specified year and the station matches the given identifier. This pattern is suitable for yearly pattern evaluation, seasonal analysis, and climate trend monitoring.
