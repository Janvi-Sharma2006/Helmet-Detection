document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("uploadForm");
    const fileInput = document.getElementById("file-input");
    const uploadedImage = document.getElementById("uploadedImage");
    const resultImage = document.getElementById("resultImage");

    form.addEventListener("submit", function (event) {
        event.preventDefault();

        let formData = new FormData();
        formData.append("image", fileInput.files[0]);

        fetch("/upload", {
            method: "POST",
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert(data.error);
            } else {
                uploadedImage.src = data.uploaded_image;
                uploadedImage.style.display = "block";

                resultImage.src = data.result_image;
                resultImage.style.display = "block";
            }
        })
        .catch(error => console.error("Error:", error));
    });
});
