/*
  AI Agents from Scratch (EN.601.213) course site.
  Two small conveniences; the page works without this file.
*/
(function () {
  "use strict";

  // 1. Menu button on small screens.
  var nav = document.querySelector(".navbar");
  var toggle = document.querySelector(".nav-toggle");

  if (nav && toggle) {
    var setOpen = function (open) {
      nav.classList.toggle("nav-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    };

    toggle.addEventListener("click", function () {
      setOpen(!nav.classList.contains("nav-open"));
    });

    var links = nav.querySelectorAll(".nav-links a");
    for (var i = 0; i < links.length; i++) {
      links[i].addEventListener("click", function () {
        setOpen(false);
      });
    }
  }

  // 2. Label today's session, or the next one, in the schedule.
  //    Rows opt in with data-date="YYYY-MM-DD".
  var rows = document.querySelectorAll(".schedule tr[data-date]");
  var now = new Date();
  var pad = function (n) {
    return (n < 10 ? "0" : "") + n;
  };
  var today = now.getFullYear() + "-" + pad(now.getMonth() + 1) + "-" + pad(now.getDate());

  for (var r = 0; r < rows.length; r++) {
    var date = rows[r].getAttribute("data-date");
    if (date >= today) {
      var cell = rows[r].querySelector(".date");
      if (cell) {
        var tag = document.createElement("span");
        tag.className = "tag";
        tag.textContent = date === today ? "Today" : "Next";
        cell.appendChild(tag);
      }
      break;
    }
  }
})();
