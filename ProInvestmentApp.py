<!DOCTYPE html>

<html class="dark" lang="en"><head>
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>WealthPath Pro | Advanced Investment Calculator</title>
<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&amp;display=swap" rel="stylesheet"/>
<script id="tailwind-config">
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        "primary": "#0f49bd",
                        "background-light": "#f6f6f8",
                        "background-dark": "#0a0a0a",
                    },
                    fontFamily: {
                        "display": ["Manrope", "sans-serif"]
                    },
                    borderRadius: {
                        "DEFAULT": "0.25rem",
                        "lg": "0.5rem",
                        "xl": "0.75rem",
                        "full": "9999px"
                    },
                },
            },
        }
    </script>
<style>
        body {
            font-family: 'Manrope', sans-serif;
        }
        .custom-scrollbar::-webkit-scrollbar {
            width: 4px;
            height: 4px;
        }
        .custom-scrollbar::-webkit-scrollbar-track {
            background: #1a1a1a;
        }
        .custom-scrollbar::-webkit-scrollbar-thumb {
            background: #2e3c5a;
            border-radius: 10px;
        }
    </style>
<style>
    body {
      min-height: max(884px, 100dvh);
    }
  </style>
  </head>
<body class="bg-background-light dark:bg-background-dark text-slate-900 dark:text-slate-100 min-h-screen flex flex-col font-display">
<!-- Header -->
<header class="sticky top-0 z-50 border-b border-primary/10 bg-background-light/80 dark:bg-background-dark/80 backdrop-blur-md">
<div class="flex items-center p-4 justify-between max-w-7xl mx-auto w-full">
<div class="flex items-center gap-3">
<div class="bg-primary p-2 rounded-lg text-white">
<span class="material-symbols-outlined text-2xl">account_balance_wallet</span>
</div>
<h1 class="text-xl font-extrabold tracking-tight">WealthPath <span class="text-primary">Pro</span></h1>
</div>
<div class="flex items-center gap-4">
<button class="p-2 hover:bg-primary/10 rounded-full transition-colors">
<span class="material-symbols-outlined">settings</span>
</button>
<div class="hidden sm:flex items-center bg-primary/10 px-3 py-1.5 rounded-full border border-primary/20">
<span class="material-symbols-outlined text-primary text-sm mr-2">monetization_on</span>
<span class="text-xs font-bold text-primary">USD ($)</span>
</div>
</div>
</div>
</header>
<main class="flex-1 max-w-7xl mx-auto w-full p-4 lg:p-6 grid grid-cols-1 lg:grid-cols-12 gap-6">
<!-- Left Sidebar: Controls & Inputs -->
<aside class="lg:col-span-4 flex flex-col gap-6">
<!-- Global Inputs Card -->
<section class="bg-white dark:bg-[#121212] p-6 rounded-xl border border-slate-200 dark:border-primary/10 shadow-sm">
<h2 class="text-lg font-bold mb-5 flex items-center gap-2">
<span class="material-symbols-outlined text-primary">tune</span>
                    Investment Core
                </h2>
<div class="space-y-5">
<div>
<label class="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-2 block">Starting Amount</label>
<div class="relative">
<span class="absolute left-3 top-1/2 -translate-y-1/2 text-slate-400">$</span>
<input class="w-full pl-8 pr-4 py-2.5 bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-primary/20 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all" type="number" value="25000"/>
</div>
</div>
<div class="grid grid-cols-2 gap-4">
<div>
<label class="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-2 block">Annual ROI (%)</label>
<input class="w-full px-4 py-2.5 bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-primary/20 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all" type="number" value="8.5"/>
</div>
<div>
<label class="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-2 block">Invest % of Pay</label>
<input class="w-full px-4 py-2.5 bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-primary/20 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent transition-all" type="number" value="15"/>
</div>
</div>
</div>
</section>
<!-- Salary Horizon Explorer -->
<section class="bg-white dark:bg-[#121212] p-6 rounded-xl border border-slate-200 dark:border-primary/10 shadow-sm flex-1 flex flex-col min-h-[400px]">
<div class="flex items-center justify-between mb-5">
<h2 class="text-lg font-bold flex items-center gap-2">
<span class="material-symbols-outlined text-primary">timeline</span>
                        Salary Horizon
                    </h2>
<button class="text-xs font-bold text-primary hover:underline flex items-center gap-1">
<span class="material-symbols-outlined text-sm">trending_up</span>
                        Quick Fill
                    </button>
</div>
<div class="flex-1 overflow-y-auto custom-scrollbar pr-2 space-y-3">
<!-- Dynamic Rows for 20 Years -->
<div class="group flex items-center justify-between p-3 bg-slate-50 dark:bg-background-dark rounded-lg border border-transparent hover:border-primary/30 transition-all">
<div class="flex flex-col">
<span class="text-[10px] font-bold text-slate-400 uppercase">Year 1</span>
<span class="text-sm font-semibold">Base Entry</span>
</div>
<div class="relative w-32">
<span class="absolute left-2 top-1/2 -translate-y-1/2 text-xs text-slate-400">$</span>
<input class="w-full pl-6 pr-2 py-1.5 text-right text-sm font-bold bg-white dark:bg-[#121212] border border-slate-200 dark:border-primary/20 rounded focus:ring-1 focus:ring-primary outline-none" type="text" value="85,000"/>
</div>
</div>
<!-- Repeated mock years for visualization -->
<div class="group flex items-center justify-between p-3 bg-slate-50 dark:bg-background-dark rounded-lg border border-transparent hover:border-primary/30 transition-all">
<div class="flex flex-col">
<span class="text-[10px] font-bold text-slate-400 uppercase">Year 2</span>
<span class="text-sm font-semibold">Projected</span>
</div>
<div class="relative w-32">
<span class="absolute left-2 top-1/2 -translate-y-1/2 text-xs text-slate-400">$</span>
<input class="w-full pl-6 pr-2 py-1.5 text-right text-sm font-bold bg-white dark:bg-[#121212] border border-slate-200 dark:border-primary/20 rounded focus:ring-1 focus:ring-primary outline-none" type="text" value="87,550"/>
</div>
</div>
<div class="group flex items-center justify-between p-3 bg-slate-50 dark:bg-background-dark rounded-lg border border-transparent hover:border-primary/30 transition-all">
<div class="flex flex-col">
<span class="text-[10px] font-bold text-slate-400 uppercase">Year 3</span>
<span class="text-sm font-semibold">Promotion?</span>
</div>
<div class="relative w-32">
<span class="absolute left-2 top-1/2 -translate-y-1/2 text-xs text-slate-400">$</span>
<input class="w-full pl-6 pr-2 py-1.5 text-right text-sm font-bold bg-white dark:bg-[#121212] border border-slate-200 dark:border-primary/20 rounded focus:ring-1 focus:ring-primary outline-none" type="text" value="105,000"/>
</div>
</div>
<!-- Spacer for scroll indicator -->
<div class="py-4 text-center">
<span class="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Adjust years 4 through 20 below</span>
<div class="mt-2 flex justify-center opacity-30">
<span class="material-symbols-outlined animate-bounce">keyboard_double_arrow_down</span>
</div>
</div>
<!-- Collapsed Years Placeholder -->
<div class="p-3 bg-primary/5 rounded-lg border border-dashed border-primary/20 flex items-center justify-center cursor-pointer hover:bg-primary/10 transition-colors">
<span class="text-xs font-bold text-primary">+ Expand Remaining 17 Years</span>
</div>
</div>
</section>
</aside>
<!-- Right Content: Charts & Metrics -->
<div class="lg:col-span-8 flex flex-col gap-6">
<!-- Hero Stats Grid -->
<div class="grid grid-cols-1 md:grid-cols-3 gap-4">
<div class="bg-primary p-6 rounded-xl text-white shadow-lg shadow-primary/20 relative overflow-hidden">
<div class="relative z-10">
<p class="text-xs font-bold text-white/70 uppercase tracking-wider mb-1">Final Balance</p>
<h3 class="text-3xl font-extrabold">$1,452,904</h3>
<p class="text-xs font-medium text-white/90 mt-2 flex items-center">
<span class="material-symbols-outlined text-sm mr-1">arrow_upward</span>
                            581% Total Growth
                        </p>
</div>
<span class="material-symbols-outlined absolute -bottom-4 -right-4 text-9xl opacity-10 rotate-12">payments</span>
</div>
<div class="bg-white dark:bg-[#121212] p-6 rounded-xl border border-slate-200 dark:border-primary/10 shadow-sm">
<p class="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-1">Total Invested</p>
<h3 class="text-2xl font-bold">$412,000</h3>
<div class="w-full bg-slate-100 dark:bg-background-dark h-1.5 mt-4 rounded-full overflow-hidden">
<div class="bg-primary h-full rounded-full" style="width: 28%"></div>
</div>
</div>
<div class="bg-white dark:bg-[#121212] p-6 rounded-xl border border-slate-200 dark:border-primary/10 shadow-sm">
<p class="text-xs font-bold text-slate-500 dark:text-slate-400 uppercase tracking-wider mb-1">Compound Interest</p>
<h3 class="text-2xl font-bold text-emerald-500">$1,040,904</h3>
<div class="w-full bg-slate-100 dark:bg-background-dark h-1.5 mt-4 rounded-full overflow-hidden">
<div class="bg-emerald-500 h-full rounded-full" style="width: 72%"></div>
</div>
</div>
</div>
<!-- Growth Visualization -->
<section class="bg-white dark:bg-[#121212] p-6 rounded-xl border border-slate-200 dark:border-primary/10 shadow-sm flex flex-col flex-1 min-h-[400px]">
<div class="flex items-center justify-between mb-8">
<div>
<h2 class="text-lg font-bold">Wealth Trajectory</h2>
<p class="text-sm text-slate-500 dark:text-slate-400">Projected growth over 20-year horizon</p>
</div>
<div class="flex bg-slate-100 dark:bg-background-dark p-1 rounded-lg">
<button class="px-3 py-1.5 bg-white dark:bg-[#1a1a1a] rounded-md shadow-sm text-xs font-bold">Area</button>
<button class="px-3 py-1.5 text-xs font-bold text-slate-500">Table</button>
</div>
</div>
<div class="flex-1 relative min-h-[300px] flex flex-col justify-end">
<!-- SVG Area Chart -->
<div class="absolute inset-0 flex items-end">
<svg class="w-full h-full" preserveaspectratio="none" viewbox="0 0 1000 400">
<defs>
<lineargradient id="chartGradient" x1="0" x2="0" y1="0" y2="1">
<stop offset="0%" stop-color="#0f49bd" stop-opacity="0.3"></stop>
<stop offset="100%" stop-color="#0f49bd" stop-opacity="0"></stop>
</lineargradient>
</defs>
<!-- Background Grid Lines -->
<line class="text-slate-200 dark:text-primary/10" stroke="currentColor" stroke-dasharray="4" x1="0" x2="1000" y1="100" y2="100"></line>
<line class="text-slate-200 dark:text-primary/10" stroke="currentColor" stroke-dasharray="4" x1="0" x2="1000" y1="200" y2="200"></line>
<line class="text-slate-200 dark:text-primary/10" stroke="currentColor" stroke-dasharray="4" x1="0" x2="1000" y1="300" y2="300"></line>
<!-- Area Fill -->
<path d="M0,380 Q100,360 200,330 T400,260 T600,180 T800,80 T1000,20 L1000,400 L0,400 Z" fill="url(#chartGradient)"></path>
<!-- Main Line -->
<path d="M0,380 Q100,360 200,330 T400,260 T600,180 T800,80 T1000,20" fill="none" stroke="#0f49bd" stroke-linecap="round" stroke-width="4"></path>
<!-- Contribution Line (Lower) -->
<path class="text-slate-400 dark:text-slate-500" d="M0,380 Q100,375 200,365 T400,340 T600,310 T800,270 T1000,220" fill="none" stroke="currentColor" stroke-dasharray="6" stroke-width="2"></path>
</svg>
</div>
<!-- Year Markers -->
<div class="relative z-10 flex justify-between px-2 pt-4 border-t border-slate-100 dark:border-primary/10 mt-auto">
<span class="text-[10px] font-bold text-slate-500">Year 0</span>
<span class="text-[10px] font-bold text-slate-500">Year 5</span>
<span class="text-[10px] font-bold text-slate-500">Year 10</span>
<span class="text-[10px] font-bold text-slate-500">Year 15</span>
<span class="text-[10px] font-bold text-slate-500">Year 20</span>
</div>
</div>
<div class="mt-6 flex flex-wrap gap-4 items-center justify-center text-[10px] font-bold uppercase tracking-widest">
<div class="flex items-center gap-2">
<div class="w-3 h-3 bg-primary rounded-full"></div>
<span class="text-slate-500">Total Portfolio</span>
</div>
<div class="flex items-center gap-2">
<div class="w-3 h-3 border-2 border-slate-400 dark:border-slate-500 rounded-full border-dashed"></div>
<span class="text-slate-500">Cumulative Contributions</span>
</div>
</div>
</section>
</div>
</main>
<!-- Bottom Navigation (App Style) -->
<nav class="sticky bottom-0 z-50 bg-white dark:bg-[#0f0f0f] border-t border-slate-200 dark:border-primary/20 pb-safe">
<div class="max-w-7xl mx-auto flex justify-around p-3">
<a class="flex flex-col items-center gap-1 text-primary" href="#">
<span class="material-symbols-outlined filled" style="font-variation-settings: 'FILL' 1">calculate</span>
<span class="text-[10px] font-bold">Calculator</span>
</a>
<a class="flex flex-col items-center gap-1 text-slate-400 hover:text-primary transition-colors" href="#">
<span class="material-symbols-outlined">analytics</span>
<span class="text-[10px] font-bold">Insights</span>
</a>
<a class="flex flex-col items-center gap-1 text-slate-400 hover:text-primary transition-colors" href="#">
<span class="material-symbols-outlined">history</span>
<span class="text-[10px] font-bold">Scenarios</span>
</a>
<a class="flex flex-col items-center gap-1 text-slate-400 hover:text-primary transition-colors" href="#">
<span class="material-symbols-outlined">person</span>
<span class="text-[10px] font-bold">Profile</span>
</a>
</div>
</nav>
<!-- Floating Action Button for Mobile -->
<button class="fixed right-6 bottom-24 bg-primary text-white w-14 h-14 rounded-full shadow-xl shadow-primary/40 flex items-center justify-center hover:scale-105 active:scale-95 transition-transform lg:hidden z-40">
<span class="material-symbols-outlined text-2xl">save</span>
</button>
</body></html>