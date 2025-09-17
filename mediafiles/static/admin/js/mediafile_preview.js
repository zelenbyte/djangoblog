document.addEventListener("DOMContentLoaded", function () {
  //
  // === Handle Existing File Uploads (Edit Mode) ===
  //
  document.querySelectorAll(".file-upload").forEach(wrapper => {
    const fileInput = wrapper.querySelector("input[name='file']");
    if (fileInput) setupFilePreview(fileInput, wrapper);
  });

  //
  // === Handle New File Uploads (No .file-upload yet) ===
  //
  const emptyInputs = document.querySelectorAll(".form-row.field-file input[name='file']");
  emptyInputs.forEach(input => {
    if (!input.closest(".file-upload")) {
      setupFilePreview(input, input.parentNode);
    }
  });

  /**
   * Setup image preview, clear checkbox, and live file preview for a file input.
   * @param {HTMLInputElement} fileInput - The <input type="file">
   * @param {HTMLElement} container - The parent container (usually .file-upload or wrapper)
   */
  function setupFilePreview(fileInput, container) {
    if (!fileInput) return;

    // --- Create or find preview image ---
    let preview = container.querySelector("img.js-admin-image-preview");
    if (!preview) {
      preview = document.createElement("img");
      preview.className = "js-admin-image-preview";
      Object.assign(preview.style, {
        maxHeight: "150px",
        display: "none",
        marginBottom: "10px",
        border: "1px solid #ddd",
        padding: "4px",
        borderRadius: "6px",
      });
    }

    // --- Wrap input and preview in a <p> if it doesn't exist ---
    let wrapperP = container.querySelector("p.js-preview-wrapper");
    if (!wrapperP) {
      wrapperP = document.createElement("p");
      wrapperP.className = "js-preview-wrapper";
      wrapperP.style.display = "block";
      fileInput.parentNode.insertBefore(wrapperP, fileInput);
      wrapperP.appendChild(preview);
      wrapperP.appendChild(fileInput);
    }

    // --- Replace "Currently:" anchor with image preview if the file is an image ---
    const link = container.querySelector("a[href]");
    let originalSrc = null;
    if (link && link.href) {
      const fileUrl = link.href;
      const extension = fileUrl.split(".").pop().toLowerCase();

      if (["jpg","jpeg","png","gif","webp"].includes(extension)) {
        // Only show image preview for image files
        originalSrc = fileUrl;
        preview.src = originalSrc;
        preview.style.display = "block";
        link.replaceWith(preview);
      } else {
        // Non-image files keep the anchor
        originalSrc = null;
      }
    }

    // --- Live preview when user selects a file ---
    fileInput.addEventListener("change", function (e) {
      const file = e.target.files && e.target.files[0];
      if (file && file.type.startsWith("image/")) {
        const reader = new FileReader();
        reader.onload = ev => {
          preview.src = ev.target.result;
          preview.style.display = "block";
        };
        reader.readAsDataURL(file);
      } else {
        preview.src = "";
        preview.style.display = "none";
      }
    });

    // --- Clear checkbox handling ---
    const clearCheckbox = container.querySelector("input[type='checkbox'][name*='-clear']");
    const changeTextNode = Array.from(container.childNodes).find(
      node => node.nodeType === Node.TEXT_NODE && node.textContent.includes("Change:")
    );

    if (clearCheckbox) {
      clearCheckbox.addEventListener("change", function () {
        if (clearCheckbox.checked) {
          // Hide preview and file input when cleared
          preview.src = "";
          preview.style.display = "none";
          fileInput.style.display = "none";
          fileInput.value = "";
          if (changeTextNode) changeTextNode.textContent = "";
        } else {
          // Restore original image if available
          if (originalSrc) {
            preview.src = originalSrc;
            preview.style.display = "block";
          }
          fileInput.style.display = "inline-block";
          if (changeTextNode) changeTextNode.textContent = "Change: ";
        }
      });
    }
  }
});
