document.addEventListener("DOMContentLoaded", function () {
  // -----------------------------
  // FILE UPLOAD PREVIEW HANDLER
  // -----------------------------
  
  // Initialize previews for all .file-upload containers
  document.querySelectorAll(".file-upload").forEach(wrapper => {
    const fileInput = wrapper.querySelector("input[type='file']");
    setupImagePreview(fileInput, wrapper);
  });

  // Initialize previews for any file inputs not wrapped in .file-upload
  const emptyUploadInputs = document.querySelectorAll(".form-row.field-image input[type='file']");
  emptyUploadInputs.forEach(input => {
    if (!input.closest(".file-upload")) {
      setupImagePreview(input, input.parentNode);
    }
  });

  /**
   * Sets up an image preview for a file input element.
   * @param {HTMLInputElement} fileInput - The file input element
   * @param {HTMLElement} container - Container element for preview and input
   */
  function setupImagePreview(fileInput, container) {
    if (!fileInput) return;

    // Create or select the preview image element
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

    // Create a wrapper <p> for preview and file input if not present
    let wrapperP = container.querySelector("p.js-preview-wrapper");
    if (!wrapperP) {
      wrapperP = document.createElement("p");
      wrapperP.className = "js-preview-wrapper";
      wrapperP.style.display = "block";
      fileInput.parentNode.insertBefore(wrapperP, fileInput);
      wrapperP.appendChild(preview);
      wrapperP.appendChild(fileInput);
    }

    // Handle existing linked image (if any)
    const link = container.querySelector("a[href]");
    let originalSrc = null;
    if (link && link.href) {
      originalSrc = link.href;
      preview.src = originalSrc;
      preview.style.display = "block";
      link.replaceWith(preview);
    }

    // File input change event - show preview of selected image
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

    // Handle clear checkbox for deleting image
    const clearCheckbox = container.querySelector("input[type='checkbox'][name*='-clear']");
    const changeTextNode = Array.from(container.childNodes).find(
      node => node.nodeType === Node.TEXT_NODE && node.textContent.includes("Change:")
    );

    if (clearCheckbox) {
      clearCheckbox.addEventListener("change", function () {
        if (clearCheckbox.checked) {
          // Clear preview and file input
          preview.src = "";
          preview.style.display = "none";
          fileInput.style.display = "none";
          fileInput.value = "";
          if (changeTextNode) changeTextNode.textContent = "";
        } else {
          // Restore original image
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

  // -------------------------------------
  // MEDIA IMAGE SELECT AS BUTTON WITH CLEAR
  // -------------------------------------
  
  const select = document.getElementById("id_media_image");
  if (select) {
    select.style.display = "none"; // Hide original select

    // Create image preview
    const preview = document.createElement("img");
    preview.className = "js-media-image-preview";
    Object.assign(preview.style, {
      maxHeight: "150px",
      marginBottom: "10px",
      border: "1px solid #ddd",
      padding: "4px",
      borderRadius: "6px",
      display: "block",
    });

    let originalSrc = null;
    if (select.value) {
      const selectedOption = select.options[select.selectedIndex];
      if (selectedOption) {
        originalSrc = "/media/media_files/" + selectedOption.text;
        preview.src = originalSrc;
        preview.style.display = "block";
      }
    }

    // Create choose button
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = "Choose Media Image";
    button.style.marginBottom = "10px";

    // Create clear checkbox
    const clearWrapper = document.createElement("label");
    clearWrapper.style.marginBottom = "10px";
    clearWrapper.style.display = "flex";
    clearWrapper.style.alignItems = "center";

    const clearCheckbox = document.createElement("input");
    clearCheckbox.type = "checkbox";
    clearCheckbox.style.marginRight = "5px";

    clearWrapper.appendChild(clearCheckbox);
    clearWrapper.appendChild(document.createTextNode("Clear"));

    // Vertical wrapper to hold preview, button, and clear checkbox
    const verticalWrapper = document.createElement("div");
    verticalWrapper.style.display = "flex";
    verticalWrapper.style.flexDirection = "column";
    verticalWrapper.style.alignItems = "flex-start";
    verticalWrapper.appendChild(preview);
    verticalWrapper.appendChild(button);
    verticalWrapper.appendChild(clearWrapper);

    select.parentNode.insertBefore(verticalWrapper, select);

    // Open media picker popup
    button.addEventListener("click", function () {
      const w = window.open("", "mediaPicker", "width=600,height=400");
      if (!w) return;

      w.document.write("<h3>Choose an Image</h3>");
      w.document.body.style.fontFamily = "sans-serif";

      Array.from(select.options).forEach(opt => {
        if (!opt.value) return;
        const img = w.document.createElement("img");
        img.src = "/media/media_files/" + opt.text;
        img.style.maxHeight = "100px";
        img.style.margin = "5px";
        img.style.cursor = "pointer";
        img.title = opt.text;

        img.addEventListener("click", function () {
          select.value = opt.value;
          preview.src = img.src;
          preview.style.display = "block";
          clearCheckbox.checked = false;
          button.style.display = "inline-block";
          w.close();
        });

        w.document.body.appendChild(img);
      });
    });

    // Clear checkbox logic
    clearCheckbox.addEventListener("change", function () {
      if (clearCheckbox.checked) {
        preview.src = "";
        preview.style.display = "none";
        select.value = "";
        button.style.display = "none";
      } else {
        button.style.display = "inline-block";
        if (originalSrc) {
          preview.src = originalSrc;
          preview.style.display = "block";
        }
      }
    });
  }
});
