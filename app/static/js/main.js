// Placeholder for future interactive features
// You can add chart initialization, API calls, etc.

console.debug("Main JS loaded");

document.addEventListener('DOMContentLoaded', () => {
	const chartEl = document.getElementById('mrsaChart');
	if (!chartEl) return; // Not on dashboard page

	// fetch('/api/mrsa_predictions')
	// 	.then(r => {
	// 		if (!r.ok) throw new Error('Failed to load MRSA predictions');
	// 		return r.json();
	// 	})
	// 	.then(data => {
	// 		const labels = data.series.map(p => p.date);
	// 		const cases = data.series.map(p => p.cases);
	// 		const ctx = chartEl.getContext('2d');
	// 		// eslint-disable-next-line no-undef
	// 		new Chart(ctx, {
	// 			type: 'line',
	// 			data: {
	// 				labels,
	// 				datasets: [{
	// 					label: 'Predicted MRSA cases',
	// 					data: cases,
	// 					tension: 0.25,
	// 					borderColor: getComputedStyle(document.documentElement).getPropertyValue('--ms-pink') || '#e3007f',
	// 					backgroundColor: 'rgba(227,0,127,0.15)',
	// 					pointRadius: 4,
	// 					pointHoverRadius: 6,
	// 					fill: true
	// 				}]
	// 			},
	// 			options: {
	// 				responsive: true,
	// 				maintainAspectRatio: false,
	// 				scales: {
	// 					y: { beginAtZero: true, title: { display: true, text: 'Cases' } },
	// 					x: { title: { display: true, text: 'Week' } }
	// 				},
	// 				plugins: {
	// 					legend: { display: true },
	// 					tooltip: { mode: 'index', intersect: false }
	// 				}
	// 			}
	// 		});
	// 	})
	// 	.catch(err => {
	// 		console.error(err);
	// 		const fallback = document.createElement('div');
	// 		fallback.className = 'alert alert-warning mt-3';
	// 		fallback.textContent = 'Unable to load MRSA predictions.';
	// 		chartEl.replaceWith(fallback);
	// 	});
});

// Simple BMI auto-calc for patient form
document.addEventListener('input', (e) => {
	const weight = parseFloat(document.getElementById('weight')?.value || '');
	const heightCm = parseFloat(document.getElementById('height')?.value || '');
	const bmiEl = document.getElementById('bmi');
	if (!bmiEl) return;
	if (weight > 0 && heightCm > 0) {
		const heightM = heightCm / 100
		const bmi = weight / (heightM * heightM);
		bmiEl.value = bmi.toFixed(1);
	} else {
		bmiEl.value = '';
	}
});

// Demo submit handler (prevent real submission)
document.addEventListener('submit', (e) => {
	if (e.target?.id === 'patientForm') {
		e.preventDefault();
		const resultBox = document.getElementById('predictionResult');
		if (resultBox) {
			resultBox.classList.remove('d-none');
			resultBox.textContent = 'This is a placeholder. Prediction logic not yet implemented.';
		}
	}
});
