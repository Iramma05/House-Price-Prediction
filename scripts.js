// Sample house data
const housesData = [
  {
    image: './thumbnails/cottage.jpg',
    title: 'Cozy Cottage',
    price: 5000000,
    location: 'bangalore',
    unit: '2bhk',
    features: ['Garden', 'Balcony']
  },
  {
    image: './thumbnails/pentoutside_round-750x750.jpeg',
    title: 'Luxury Penthouse',
    price: 20000000,
    location: 'mumbai',
    unit: '4bhk',
    features: ['Swimming Pool', 'Air Conditioning', 'Furnished']
  },
  {
    image: './thumbnails/homre.jpg',
    title: 'Modern Apartment',
    price: 8000000,
    location: 'delhi',
    unit: '3bhk',
    features: ['Balcony', 'Air Conditioning']
  },
  {
    image: './thumbnails/cottage.jpg',
    title: 'Rustic Villa',
    price: 12000000,
    location: 'hyderabad',
    unit: '5bhk',
    features: ['Garden', 'Furnished', 'Swimming Pool']
  }
];

let selectedPrice = null;

function addPrice() {
  const budget = prompt("Enter your budget (in ₹):");
  if (!budget || isNaN(budget) || parseInt(budget) <= 0) {
    alert("Please enter a valid budget.");
    return;
  }
  selectedPrice = parseInt(budget);
  alert(`You have set your budget to ₹${selectedPrice.toLocaleString()}.`);
}

function filterHouses() {
  const location = document.getElementById('location').value;
  const residentialUnit = document.getElementById('residential-unit').value;
  const selectedFeatures = Array.from(document.querySelectorAll('.sidebar input[type="checkbox"]:checked')).map(
    (checkbox) => checkbox.value
  );

  if (!selectedPrice) {
    alert("Please set your budget by clicking 'Add Price'.");
    return;
  }

  const filteredHouses = housesData.filter((house) => {
    const hasRequiredFeatures = selectedFeatures.every((feature) => house.features.includes(feature));
    return (
      (!location || house.location === location) &&
      (!selectedPrice || house.price <= selectedPrice) &&
      (!residentialUnit || house.unit === residentialUnit) &&
      hasRequiredFeatures
    );
  });

  displayFilteredHouses(filteredHouses);
}

function displayFilteredHouses(houses) {
  const offersContainer = document.getElementById('offers-container');
  offersContainer.innerHTML = ''; // Clear previous results

  if (houses.length === 0) {
    offersContainer.innerHTML = `<p>No houses match your criteria. Please adjust your inputs.</p>`;
    return;
  }

  houses.forEach((house) => {
    const houseDiv = document.createElement('div');
    houseDiv.classList.add('offer');
    houseDiv.innerHTML = `
      <img src="${house.image}" alt="House">
      <h3>${house.title}</h3>
      <p>Price: ₹${house.price.toLocaleString()}</p>
      <p>Location: ${house.location}</p>
      <p>Unit: ${house.unit}</p>
      <ul class="features">${house.features.map((feature) => `<li>${feature}</li>`).join('')}</ul>
      <button class="book-now-button" onclick="bookNow()">Book Now</button>
    `;
    offersContainer.appendChild(houseDiv);
  });
}

function bookNow() {
  alert("Thank you for booking your dream house!");
}
