import pandas as pd

# Sample dataset with 100 cities in India
cities_data = {
    "city": [
        "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Ahmedabad", "Chennai", "Kolkata", "Surat", "Pune", "Jaipur",
        "Lucknow", "Kanpur", "Nagpur", "Indore", "Thane", "Bhopal", "Visakhapatnam", "Patna", "Vadodara", "Ghaziabad",
        "Ludhiana", "Agra", "Nashik", "Faridabad", "Meerut", "Rajkot", "Kalyan-Dombivli", "Vasai-Virar", "Varanasi",
        "Srinagar", "Aurangabad", "Dhanbad", "Amritsar", "Navi Mumbai", "Allahabad", "Ranchi", "Howrah", "Coimbatore",
        "Jabalpur", "Gwalior", "Vijayawada", "Jodhpur", "Madurai", "Raipur", "Kota", "Chandigarh", "Guwahati", "Solapur",
        "Hubli-Dharwad", "Bareilly", "Moradabad", "Mysore", "Gurgaon", "Aligarh", "Jalandhar", "Tiruchirappalli",
        "Bhubaneswar", "Salem", "Mira-Bhayandar", "Thiruvananthapuram", "Bhiwandi", "Saharanpur", "Gorakhpur", "Guntur",
        "Bikaner", "Amravati", "Noida", "Jamshedpur", "Bhilai", "Cuttack", "Firozabad", "Kochi", "Bhavnagar",
        "Dehradun", "Durgapur", "Asansol", "Nanded", "Kolhapur", "Ajmer", "Gulbarga", "Jamnagar", "Ujjain",
        "Loni", "Siliguri", "Jhansi", "Ulhasnagar", "Nellore", "Jammu", "Belgaum", "Mangalore", "Tirunelveli",
        "Malegaon", "Gaya", "Ambattur", "Tirupati", "Udaipur", "Maheshtala", "Davanagere", "Kozhikode",
        "Akola", "Kurnool", "Rajpur Sonarpur", "Bokaro", "South Dumdum", "Bellary", "Patiala", "Gopalpur"
    ],
    "lat": [
        19.0760, 28.7041, 12.9716, 17.3850, 23.0225, 13.0827, 22.5726, 21.1702, 18.5204, 26.9124,
        26.8467, 26.4499, 21.1458, 22.7196, 19.2183, 23.2599, 17.6868, 25.5941, 22.3072, 28.6692,
        30.9005, 27.1767, 19.9975, 28.4089, 28.9845, 22.3039, 19.2403, 19.3919, 25.3176, 34.0837,
        19.8762, 23.7957, 31.6340, 19.0330, 25.4358, 23.3441, 22.5958, 11.0168, 23.1815, 26.2183,
        16.5062, 26.2389, 9.9252, 21.2514, 25.2138, 30.7333, 26.1445, 17.6599, 15.3647, 28.3686,
        28.8389, 12.2958, 28.4595, 27.8974, 31.3260, 10.7905, 20.2961, 11.6643, 19.2952, 8.5241,
        19.2813, 29.9640, 26.7606, 16.3067, 28.0229, 20.9374, 28.5355, 22.8046, 21.1938, 20.4625,
        27.1509, 9.9312, 21.7645, 30.3165, 23.4806, 23.6739, 19.1383, 16.7050, 26.4499, 22.4707,
        23.1824, 26.7271, 25.4484, 19.2183, 14.4426, 32.7320, 15.8497, 12.9121, 8.7139, 20.5537,
        24.7969, 13.1141, 13.6288, 24.5854, 22.5721, 14.4645, 11.2588, 19.8690, 15.8281, 22.4386,
        23.6693, 22.5922, 15.1394, 30.3398, 19.3940
    ],
    "lon": [
        72.8777, 77.1025, 77.5946, 78.4867, 72.5714, 80.2707, 88.3639, 72.8311, 73.8567, 75.7873,
        80.9462, 80.3319, 79.0882, 75.8577, 72.9781, 77.4126, 83.2185, 85.1376, 73.1812, 77.4538,
        75.8573, 78.0081, 73.7898, 77.3178, 77.7064, 70.8022, 73.1305, 72.8397, 82.9739, 74.7973,
        75.3433, 86.4304, 74.8723, 73.0297, 81.8463, 86.3270, 88.2636, 76.9558, 79.9864, 78.1828,
        80.6480, 73.0243, 78.1198, 81.6296, 77.6128, 76.7794, 91.7362, 75.9064, 75.1240, 77.8303,
        78.8186, 76.6394, 75.5762, 78.7047, 85.8245, 78.1483, 72.8544, 76.9366, 85.3688, 83.3663,
        73.3119, 77.7754, 77.3910, 86.2029, 81.3893, 85.8990, 78.3942, 76.2673, 72.1362, 77.9951,
        87.3296, 86.9996, 77.2935, 74.2433, 74.6412, 76.3392, 76.1304, 75.6366, 75.7775, 77.2167,
        88.3987, 78.5696, 73.0059, 79.9738, 78.7233, 74.8907, 81.8458, 79.8105, 74.5401, 81.6490,
        88.4251, 86.1511, 88.4273, 76.9295, 76.3922, 85.9925
    ]
}

# Create DataFrame
cities_df = pd.DataFrame(cities_data)

# Save to CSV
cities_file_path = "cities1.csv"
cities_df.to_csv(cities_file_path, index=False)

# Return file path for download
cities_file_path
