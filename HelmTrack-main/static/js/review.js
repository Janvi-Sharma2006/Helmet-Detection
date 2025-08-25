const reviewForm = document.getElementById("reviewForm");
const reviewList = document.getElementById("reviewList");
const reviewMessage = document.getElementById("reviewMessage");

const isValidEmail = (email) => {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
};
const loadReviews = () => {
    const reviews = JSON.parse(localStorage.getItem("reviews")) || [];
    reviewList.innerHTML = "";

    reviews.forEach((review) => {
        const li = document.createElement("li");
        li.innerHTML = `<strong>${review.name} (${review.rating} ⭐):</strong> ${review.message}`;
        reviewList.appendChild(li);
    });
};
const saveReview = (name, rating, message) => {
    const reviews = JSON.parse(localStorage.getItem("reviews")) || [];
    reviews.push({ name, rating, message });
    localStorage.setItem("reviews", JSON.stringify(reviews));
};
if (reviewForm) {
    reviewForm.addEventListener("submit", (event) => {
        event.preventDefault();
        const name = document.getElementById("name").value.trim();
        const email = document.getElementById("email").value.trim();
        const rating = document.getElementById("rating").value;
        const message = document.getElementById("message").value.trim();

        if (!name || !email || !rating || !message) {
            reviewMessage.textContent = "Please fill in all fields!";
            reviewMessage.style.color = "red";
            return;
        }

        if (!isValidEmail(email)) {
            reviewMessage.textContent = "Please enter a valid email!";
            reviewMessage.style.color = "red";
            return;
        }

        saveReview(name, rating, message);

        loadReviews();

        reviewMessage.textContent = "Thank you for your review!";
        reviewMessage.style.color = "green";
        setTimeout(() => {
            reviewMessage.textContent = "";
        }, 3000);

        reviewForm.reset();
    });

    loadReviews();
}
