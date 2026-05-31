// Membuat map
var map = L.map('map').setView([-6.2, 106.816666], 10);

// Basemap OSM
L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap'
}).addTo(map);

// Load GeoJSON
fetch('GEOJSON.geojson')
    .then(response => response.json())
    .then(data => {

        var geojson = L.geoJSON(data).addTo(map);

        // Zoom ke data
        map.fitBounds(geojson.getBounds());

    })
    .catch(error => console.log(error));