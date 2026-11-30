(function(){
var h=document.querySelector('header');
var b=document.querySelector('.burger');
if(b){b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');b.textContent=o?'Close':'Menu'})}
var p=location.pathname.split('/').pop()||'index.html';
document.querySelectorAll('header nav a').forEach(function(a){if(a.getAttribute('href')===p)a.setAttribute('aria-current','page')});
if('IntersectionObserver' in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.12});
 document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('on')})}
})();
