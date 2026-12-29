// Detectar la página actual
const enlaces = document.querySelectorAll("nav a");

enlaces.forEach(enlace => {

    if (enlace.pathname === window.location.pathname) {
        enlace.style.color = "#58c4dd";
    }

});