const infoBox = document.getElementById("info-box");
const infoTitle = document.getElementById("info-title");
const infoDesc = document.getElementById("info-desc");

document.querySelectorAll(".marker").forEach(marker => {

    marker.addEventListener("mouseenter", () => {
        infoBox.style.display = "block";
        infoTitle.textContent = marker.dataset.name;
        infoDesc.textContent = marker.dataset.desc;
    });

    marker.addEventListener("mousemove", (e) => {
        infoBox.style.left = e.pageX + 15 + "px";
        infoBox.style.top = e.pageY + 15 + "px";
    });

    marker.addEventListener("mouseleave", () => {
        infoBox.style.display = "none";
    });

});


const title = document.getElementById("info-title");
const desc = document.getElementById("info-desc");

document.querySelectorAll(".marker").forEach(marker => {

    marker.addEventListener("mouseenter", () => {
        title.textContent = marker.dataset.name;
        desc.textContent = marker.dataset.desc;
    });

});
