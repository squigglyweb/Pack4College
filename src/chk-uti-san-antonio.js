
(function () {
  var KEY = "p4c-uti-san-antonio-packed";
  var boxes = Array.prototype.slice.call(document.querySelectorAll(".items input"));
  var count = document.getElementById("count"), fill = document.getElementById("fill");
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save() { var s = {}; boxes.forEach(function (b) { if (b.checked) s[b.id] = 1; }); try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function burst() {
    if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    var box = document.createElement("div"), cols = ["#f2b705", "#16233b", "#7fb2ff"];
    box.className = "confetti"; box.setAttribute("aria-hidden", "true");
    for (var i = 0; i < 80; i++) {
      var p = document.createElement("i");
      p.style.left = (Math.random() * 100) + "%"; p.style.background = cols[i % 3];
      p.style.animationDelay = (Math.random() * 0.5) + "s"; p.style.transform = "rotate(" + (Math.random() * 360) + "deg)";
      box.appendChild(p);
    }
    document.body.appendChild(box);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 3000);
  }
  function render() {
    var n = boxes.filter(function (b) { return b.checked; }).length;
    count.textContent = n + " of " + boxes.length + " packed";
    if (boxes.length && n === boxes.length) count.textContent = "High four! All " + n + " packed";
    fill.style.width = (boxes.length ? (n / boxes.length) * 100 : 0) + "%";
    Array.prototype.forEach.call(document.querySelectorAll(".group"), function (gp) {
      var gb = Array.prototype.slice.call(gp.querySelectorAll("input"));
      gp.querySelector(".gc").textContent = gb.filter(function (b) { return b.checked; }).length + " of " + gb.length;
    });
  }
  var saved = load();
  boxes.forEach(function (b) { if (saved[b.id]) b.checked = true; b.addEventListener("change", function () { save(); render(); if (boxes.every(function (x) { return x.checked || x.closest("li").hidden; })) burst(); }); });
  document.getElementById("reset").addEventListener("click", function () { boxes.forEach(function (b) { b.checked = false; }); save(); render(); });
  document.getElementById("signup-form").addEventListener("submit", function (e) {
    e.preventDefault();
    document.getElementById("signup-status").textContent = "Sample only. Nothing was sent, because signup is not connected yet.";
  });
  Array.prototype.forEach.call(document.querySelectorAll(".shop"), function (b) {
    b.addEventListener("click", function () { b.textContent = "Link not connected yet"; });
  });
  var RULES = [[["air fryer", "airfryer"], "yes", "Air fryer", "On the CHS suggested items list."], [["toaster oven"], "both", "Toaster oven", "It is on the suggested list and on the do-not-bring list. Ask CHS before you pack one."], [["warmer"], "yes", "Candle warmer", "On the suggested list. Candles themselves are not allowed."], [["candle", "incense"], "no", "Candles and incense", "On the do-not-bring list. A candle warmer is fine."], [["pet", "dog", "cat", "animal"], "no", "Pets", "Animals are on the do-not-bring list for shared housing. UTI points students with pets to independent housing."], [["extension cord"], "no", "Extension cord", "On the do-not-bring list. A power strip is on the suggested list."], [["power strip", "surge"], "yes", "Power strip", "On the suggested items list."], [["pocket kni", "swiss army", "hunting kni", "knife", "knives"], "no", "Pocket and hunting knives", "Pocket knives, Swiss Army knives and hunting knives are all on the do-not-bring list."], [["gun", "firearm", "weapon", "ammo", "paintball", "pellet", "sword", "martial"], "no", "Weapons", "Any weapon is on the do-not-bring list, including firearms, ammunition, paintball and pellet guns, swords and martial arts equipment."], [["george foreman", "grill"], "no", "Grills", "Charcoal, electric, gas and George Foreman grills are on the do-not-bring list."], [["fry pan", "frying pan", "skillet"], "no", "Electric fry pan", "On the do-not-bring list."], [["heater"], "no", "Portable heater", "On the do-not-bring list. Heat is included with the apartment."], [["halogen"], "no", "Halogen lamp", "Any lamp with a halogen bulb is on the do-not-bring list."], [["lamp"], "limits", "Desk lamp", "On the suggested list, as long as it does not use a halogen bulb."], [["coffee", "keurig"], "yes", "Coffee maker", "On the suggested items list."], [["crock", "slow cooker"], "yes", "Crock-Pot", "On the suggested items list."], [["hot plate", "coil"], "no", "Appliances with an exposed heating coil", "On the do-not-bring list. Ask CHS about a specific appliance."], [["firework", "compressed gas", "propane"], "no", "Fireworks and compressed gas", "Both are on the do-not-bring list."], [["tv", "television"], "yes", "TV", "On the suggested list. See what your roommates bring first."], [["fan"], "yes", "Fan", "On the suggested items list."], [["vacuum"], "yes", "Vacuum", "On the suggested list. CHS says shared items like this are worth bringing if you want them."], [["vape", "smok", "cigarette"], "no", "Smoking and vaping", "Not allowed inside any CHS apartment. Some communities ban it outdoors as well."]];
  var SHORT = "UTI San Antonio", FIRST = "air fryer";
  var WORD = { yes: "Yes", no: "No", limits: "Yes, with limits", both: "The list says both" };
  var CLS = { yes: "yes", no: "no", limits: "limits", both: "limits" };
  var cin = document.getElementById("check-input"), cout = document.getElementById("check-out");
  function esc(t) { var d = document.createElement("div"); d.textContent = t; return d.innerHTML; }
  function check(q, example) {
    q = (q || "").toLowerCase().trim();
    if (!q) return;
    var hit = null;
    for (var i = 0; i < RULES.length && !hit; i++) {
      for (var j = 0; j < RULES[i][0].length; j++) {
        var k = RULES[i][0][j];
        if (q.indexOf(k) !== -1 || (q.length > 2 && k.indexOf(q) === 0)) { hit = RULES[i]; break; }
      }
    }
    if (hit) {
      cout.innerHTML = '<span class="tag">' + (example ? "Example: " : "") + esc(hit[2]) + '</span><strong class="' + CLS[hit[1]] + '">' + WORD[hit[1]] + '</strong><p>' + esc(hit[3]) + '</p>';
    } else {
      cout.innerHTML = '<span class="tag">' + esc(q) + '</span><strong class="unknown">Not on the list</strong><p>The published list is not complete. Ask the housing office before you buy it.</p>';
    }
  }
  cin.addEventListener("input", function () { if (cin.value.trim()) check(cin.value, false); else check(FIRST, true); });
  Array.prototype.forEach.call(document.querySelectorAll("#check-chips button"), function (b) {
    b.addEventListener("click", function () { cin.value = b.getAttribute("data-q"); check(cin.value, false); });
  });
  document.getElementById("fix-btn").addEventListener("click", function () { this.textContent = "Corrections form is not connected in this sample"; });
  if (window.matchMedia && window.matchMedia("(min-width: 1040px)").matches) {
    Array.prototype.forEach.call(document.querySelectorAll("details.group, details.fold, details.whyd"), function (d) { d.open = true; });
  }
  check(FIRST, true);
  render();
})();
