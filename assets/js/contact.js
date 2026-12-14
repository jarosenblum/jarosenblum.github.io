// Preserve preselected inquiry links, including the earlier service label.
const serviceSelect = document.getElementById('inquiry-service');
const requestedService = new URLSearchParams(window.location.search).get('service');
const aliases = { 'AI integration and evaluation': 'AI evaluation and responsible adoption' };
const selectedService = Object.prototype.hasOwnProperty.call(aliases, requestedService) ? aliases[requestedService] : requestedService;
if (serviceSelect && selectedService && [...serviceSelect.options].some(option => option.value === selectedService)) {
  serviceSelect.value = selectedService;
}
