// Keep ordinary printing intact. Limit the explicit sheet action to the checklist.
const pilotPrint = document.getElementById('print-pilot');
if (pilotPrint && typeof window.print === 'function') {
  pilotPrint.hidden = false;
  window.addEventListener('afterprint', () => document.body.classList.remove('printing-pilot'));
  pilotPrint.addEventListener('click', () => {
    document.body.classList.add('printing-pilot');
    window.print();
  });
}
