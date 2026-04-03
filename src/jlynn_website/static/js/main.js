/**
 * main.js — Jennifer Lynn, LCSW website
 *
 * Responsibilities:
 *  - Mobile navigation toggle
 *  - Contact form client-side validation and thank-you message
 *
 * No data is ever submitted to a server; the contact form is purely
 * presentational with no backend handling or storage of personal information.
 */

(function () {
  "use strict";

  /* ------------------------------------------------------------------ */
  /* Mobile navigation toggle                                            */
  /* ------------------------------------------------------------------ */

  const toggle = document.querySelector(".nav-toggle");
  const navList = document.querySelector(".nav-list");

  if (toggle && navList) {
    toggle.addEventListener("click", function () {
      const isOpen = navList.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(isOpen));
    });

    // Close nav when a link is clicked (smooth-scroll SPA behaviour)
    navList.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        navList.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  /* ------------------------------------------------------------------ */
  /* Contact form — static only, no server submission                    */
  /* ------------------------------------------------------------------ */

  const form = document.getElementById("contact-form");
  const thanks = document.getElementById("contact-thanks");

  if (form && thanks) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();

      // Clear previous validation state
      form.querySelectorAll(".invalid").forEach(function (el) {
        el.classList.remove("invalid");
      });

      // Validate required fields
      const required = form.querySelectorAll("[required]");
      let valid = true;

      required.forEach(function (field) {
        if (!field.value.trim()) {
          field.classList.add("invalid");
          valid = false;
        }
      });

      if (!valid) {
        // Focus the first invalid field for accessibility
        const first = form.querySelector(".invalid");
        if (first) {
          first.focus();
        }
        return;
      }

      // Show thank-you message and hide the form
      form.hidden = true;
      thanks.hidden = false;
      thanks.focus();
    });

    // Remove invalid class on input so feedback clears as the user types
    form.querySelectorAll("input, textarea").forEach(function (field) {
      field.addEventListener("input", function () {
        field.classList.remove("invalid");
      });
    });
  }
})();
