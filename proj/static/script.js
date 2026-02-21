document.getElementById("getWeatherBtn").addEventListener("click", async () => {
  const city = document.getElementById("cityInput").value.trim();
  if (!city) {
    alert("Please enter a city name!");
    return;
  }

  const res = await fetch("/get_weather", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ city })
  });

  const data = await res.json();

  if (data.status === "success") {
    const w = data.data;
    document.getElementById("weatherResult").innerHTML = `
      <h2>${w.city}</h2>
      <p>🌡️ Temp: ${w.temp}°C (Feels like ${w.feels_like}°C)</p>
      <p>💧 Humidity: ${w.humidity}% | 🌬️ Wind: ${w.wind_speed} m/s</p>
      <p>${w.description}</p>
    `;

    if (window.map) map.remove();
    window.map = L.map("map").setView([w.lat, w.lon], 10);
    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      attribution: '&copy; OpenStreetMap contributors'
    }).addTo(window.map);
    L.marker([w.lat, w.lon]).addTo(window.map).bindPopup(w.city).openPopup();
  } else {
    document.getElementById("weatherResult").innerText = data.message;
  }
});
