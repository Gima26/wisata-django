
function revealOnScroll() {
    const sections = document.querySelectorAll('section');
    const triggerBottom = window.innerHeight * 0.85;
    sections.forEach(section => {
        const sectionTop = section.getBoundingClientRect().top;
        if(sectionTop < triggerBottom) section.classList.add('show');
    });
}
window.addEventListener('scroll', revealOnScroll);
window.addEventListener('load', revealOnScroll);

// Navbar active
const sections = document.querySelectorAll('section');
const navLinks = document.querySelectorAll('nav a');
window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop - 80;
        if(window.scrollY >= sectionTop) current = section.getAttribute('id');
    });
    navLinks.forEach(link => {
        link.classList.remove('active');
        if(link.getAttribute('href') === '#' + current) link.classList.add('active');
    });
});

// Lightbox
const galleryImages = [
    {% for g in galeri_list %}
    { url: "{{ g.gambar.url|escapejs }}", title: "{{ g.judul|escapejs }}", desc: "{{ g.keterangan|escapejs }}" }{% if not forloop.last %},{% endif %}
    {% endfor %}
];
let currentIndex = 0;
function openLightbox(index) {
    currentIndex = index;
    showImage();
    const lightbox = new bootstrap.Modal(document.getElementById('lightboxModal'));
    lightbox.show();
}
function showImage() {
    if(galleryImages.length===0) return;
    const g = galleryImages[currentIndex];
    const img = document.getElementById('lightboxImage');
    img.style.opacity = 0; img.style.transform = 'scale(0.9)';
    setTimeout(()=>{
        img.src = g.url;
        document.getElementById('lightboxTitle').innerText = g.title;
        document.getElementById('lightboxDesc').innerText = g.desc;
        img.style.opacity = 1; img.style.transform = 'scale(1)';
    },200);
}
function nextImage() {
    if(galleryImages.length===0) return;
    currentIndex = (currentIndex+1) % galleryImages.length;
    showImage();
}
function prevImage() {
    if(galleryImages.length===0) return;
    currentIndex = (currentIndex-1 + galleryImages.length) % galleryImages.length;
    showImage();
}