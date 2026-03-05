document.addEventListener("DOMContentLoaded", () => {
    const title = document.getElementById("info-title");
    const desc = document.getElementById("info-desc");
    const infoImage = document.getElementById("info-image");

    document.querySelectorAll(".marker").forEach(marker => {

        marker.addEventListener("mouseenter", () => {
            title.textContent = marker.dataset.name;
            desc.textContent = marker.dataset.desc;
            
            // Determine folder based on marker type (town = Major, minor = Minor)
            const folder = marker.classList.contains("town") ? "Major" : "Minor";
            // Remove spaces to match renamed files
            const filename = marker.dataset.name.replace(/ /g, '') + '.png';
            const imagePath = `/Images/${folder}/${filename}`;
            infoImage.src = imagePath;
            infoImage.alt = marker.dataset.name;
            infoImage.style.display = 'block';
            
            // Hide image if it fails to load
            infoImage.onerror = () => {
                infoImage.style.display = 'none';
            };
        });

    });
});
