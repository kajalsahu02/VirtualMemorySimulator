// --- Virtual Memory Algorithms ---

function fifoAlgorithm(pages, numFrames) {
    let memory = [];
    let pageFaults = 0;
    let hits = 0;
    let states = [];

    for (let page of pages) {
        let isFault = false;
        if (memory.includes(page)) {
            hits++;
        } else {
            pageFaults++;
            isFault = true;
            if (memory.length < numFrames) {
                memory.push(page);
            } else {
                memory.shift();
                memory.push(page);
            }
        }
        states.push({
            page: page,
            memory: [...memory],
            isFault: isFault
        });
    }

    return {
        pageFaults,
        hitRatio: pages.length > 0 ? (hits / pages.length) : 0,
        states
    };
}

function lruAlgorithm(pages, numFrames) {
    let memory = []; // we use array as timeline, end is most recent
    let pageFaults = 0;
    let hits = 0;
    let states = [];

    for (let page of pages) {
        let isFault = false;
        let index = memory.indexOf(page);
        
        if (index !== -1) {
            hits++;
            // Move to end (most recently used)
            memory.splice(index, 1);
            memory.push(page);
        } else {
            pageFaults++;
            isFault = true;
            if (memory.length < numFrames) {
                memory.push(page);
            } else {
                memory.shift(); // Remove least recently used
                memory.push(page);
            }
        }
        states.push({
            page: page,
            memory: [...memory],
            isFault: isFault
        });
    }

    return {
        pageFaults,
        hitRatio: pages.length > 0 ? (hits / pages.length) : 0,
        states
    };
}

function optimalAlgorithm(pages, numFrames) {
    let memory = [];
    let pageFaults = 0;
    let hits = 0;
    let states = [];

    for (let i = 0; i < pages.length; i++) {
        let page = pages[i];
        let isFault = false;
        
        if (memory.includes(page)) {
            hits++;
        } else {
            pageFaults++;
            isFault = true;
            if (memory.length < numFrames) {
                memory.push(page);
            } else {
                let farthestTime = -1;
                let pageToReplace = -1;
                
                for (let memPage of memory) {
                    let nextUse = pages.slice(i + 1).indexOf(memPage);
                    if (nextUse === -1) {
                        pageToReplace = memPage;
                        break;
                    } else if (nextUse > farthestTime) {
                        farthestTime = nextUse;
                        pageToReplace = memPage;
                    }
                }
                
                memory.splice(memory.indexOf(pageToReplace), 1);
                memory.push(page);
            }
        }
        states.push({
            page: page,
            memory: [...memory],
            isFault: isFault
        });
    }

    return {
        pageFaults,
        hitRatio: pages.length > 0 ? (hits / pages.length) : 0,
        states
    };
}

// --- DOM Manipulation & UI Logic ---

document.addEventListener('DOMContentLoaded', () => {
    const btnRandomize = document.getElementById('btnRandomize');
    const btnRun = document.getElementById('btnRun');
    const btnCompare = document.getElementById('btnCompare');
    
    const inpNumFrames = document.getElementById('numFrames');
    const inpRefString = document.getElementById('refString');
    const selAlgo = document.getElementById('algoSelect');
    
    const outFaults = document.getElementById('pageFaultsOut');
    const outHitRatio = document.getElementById('hitRatioOut');
    const memoryMap = document.getElementById('memoryMap');
    
    const chartModal = document.getElementById('chartModal');
    const closeBtn = document.querySelector('.close-btn');
    
    let chartInstance = null;

    btnRandomize.addEventListener('click', () => {
        let arr = [];
        for(let i=0; i<15; i++) {
            arr.push(Math.floor(Math.random() * 10));
        }
        inpRefString.value = arr.join(', ');
    });

    const getInputs = () => {
        const frames = parseInt(inpNumFrames.value, 10);
        if (isNaN(frames) || frames <= 0) {
            alert('Please enter a valid number of frames.');
            return null;
        }
        
        const rawString = inpRefString.value;
        const pages = rawString.split(',').map(s => parseInt(s.trim())).filter(n => !isNaN(n));
        
        if (pages.length === 0) {
            alert('Please enter a valid reference string.');
            return null;
        }
        
        return { pages, frames };
    };

    btnRun.addEventListener('click', () => {
        const inputs = getInputs();
        if (!inputs) return;
        
        const algoName = selAlgo.value;
        let res;
        
        if (algoName === 'FIFO') res = fifoAlgorithm(inputs.pages, inputs.frames);
        else if (algoName === 'LRU') res = lruAlgorithm(inputs.pages, inputs.frames);
        else res = optimalAlgorithm(inputs.pages, inputs.frames);
        
        // Update Metrics
        outFaults.textContent = res.pageFaults;
        outHitRatio.textContent = res.hitRatio.toFixed(2);
        
        // Render Memory Map
        memoryMap.innerHTML = '';
        res.states.forEach((state, i) => {
            const row = document.createElement('div');
            row.className = 'map-row';
            row.style.animationDelay = `${i * 0.05}s`;
            
            const pageLabel = document.createElement('div');
            pageLabel.className = 'map-page';
            pageLabel.textContent = `P: ${state.page}`;
            row.appendChild(pageLabel);
            
            const framesContainer = document.createElement('div');
            framesContainer.className = 'map-frames';
            
            // Render actual memory frames
            for(let f=0; f < inputs.frames; f++) {
                const box = document.createElement('div');
                box.className = 'frame-box';
                if (f < state.memory.length) {
                    box.textContent = state.memory[f];
                    if (state.isFault && state.memory[f] === state.page) { // roughly highlights newest array insert
                        box.classList.add('fault');
                    }
                } else {
                    box.textContent = '-';
                }
                framesContainer.appendChild(box);
            }
            
            row.appendChild(framesContainer);
            memoryMap.appendChild(row);
        });
        
        // Auto scroll to bottom smoothly
        setTimeout(() => {
            memoryMap.scrollTop = memoryMap.scrollHeight;
        }, 100);
    });

    // Chart Comparison logic
    btnCompare.addEventListener('click', () => {
        const inputs = getInputs();
        if (!inputs) return;
        
        const resFIFO = fifoAlgorithm(inputs.pages, inputs.frames);
        const resLRU = lruAlgorithm(inputs.pages, inputs.frames);
        const resOpt = optimalAlgorithm(inputs.pages, inputs.frames);
        
        chartModal.classList.add('visible');
        
        const ctx = document.getElementById('comparisonChart').getContext('2d');
        
        if (chartInstance) {
            chartInstance.destroy();
        }
        
        chartInstance = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: ['FIFO', 'LRU', 'Optimal'],
                datasets: [{
                    label: 'Total Page Faults',
                    data: [resFIFO.pageFaults, resLRU.pageFaults, resOpt.pageFaults],
                    backgroundColor: [
                        'rgba(255, 87, 34, 0.8)',
                        'rgba(33, 150, 243, 0.8)',
                        'rgba(76, 175, 80, 0.8)'
                    ],
                    borderColor: [
                        'rgba(255, 87, 34, 1)',
                        'rgba(33, 150, 243, 1)',
                        'rgba(76, 175, 80, 1)'
                    ],
                    borderWidth: 1,
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { color: '#a0a0a0' }
                    },
                    x: {
                        ticks: { color: '#ffffff', font: { size: 14 } }
                    }
                },
                plugins: {
                    legend: {
                        labels: { color: '#ffffff' }
                    }
                }
            }
        });
    });

    closeBtn.addEventListener('click', () => {
        chartModal.classList.remove('visible');
    });
});
