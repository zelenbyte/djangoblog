// -------------------------------------------------------------------
// Dynamic field toggle based on link type selection
// -------------------------------------------------------------------
document.addEventListener("DOMContentLoaded", function () {
    function toggleFields() {
        const linkType = document.getElementById("id_link_type").value;

        const urlField = document.querySelector(".form-row.field-url");
        const categoryField = document.querySelector(".form-row.field-category");
        const tagField = document.querySelector(".form-row.field-tag");

        // Hide all fields initially
        if (urlField) urlField.style.display = "none";
        if (categoryField) categoryField.style.display = "none";
        if (tagField) tagField.style.display = "none";

        // Show the relevant field based on selected link type
        if (linkType === "url" && urlField) urlField.style.display = "block";
        if (linkType === "category" && categoryField) categoryField.style.display = "block";
        if (linkType === "tag" && tagField) tagField.style.display = "block";
    }

    // Add event listener to the link type select field
    const select = document.getElementById("id_link_type");
    if (select) {
        select.addEventListener("change", toggleFields);
        toggleFields(); // Initialize on page load
    }
});
