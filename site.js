(function(){
  var footer=document.querySelector('.footer-bottom');
  if(footer)footer.textContent='© 2025–'+new Date().getFullYear()+' PVS Khalsa. All rights reserved.';
})();
(function(){
  var btn=document.querySelector('.menu-toggle');
  var list=document.getElementById('primary-menu');
  if(!btn||!list)return;
  btn.addEventListener('click',function(){
    var open=list.classList.toggle('open');
    btn.setAttribute('aria-expanded',open?'true':'false');
  });
})();
