from utils import normalize_area, normalize_bathrooms, normalize_bedrooms, predict_price

print(normalize_area(5000), normalize_bedrooms(3), normalize_bathrooms(3))

value = predict_price("Agra", 5000, True, False, False, False, True, False, 3, 3)
print(value)
