// Prefill only an existing service option; native POST works without JavaScript.
const serviceSelect = document.getElementById('inquiry-service');
const requestedService = new URLSearchParams(window.location.search).get('service');
if (serviceSelect && requestedService && [...serviceSelect.options].some(option => option.value === requestedService)) {
  serviceSelect.value = requestedService;
}
