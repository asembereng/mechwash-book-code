@import "tailwindcss";

/* Custom base styles */
@layer base {
  body {
    @apply font-sans text-gray-900 bg-gray-50;
  }
  h1 { @apply text-3xl font-bold; }
  h2 { @apply text-2xl font-semibold; }
  h3 { @apply text-xl font-semibold; }
}

/* Custom component classes */
@layer components {
  .btn-primary {
    @apply inline-flex items-center px-4 py-2 bg-blue-600 text-white
           text-sm font-medium rounded-md hover:bg-blue-700
           focus:outline-none focus:ring-2 focus:ring-blue-500
           disabled:opacity-50 disabled:cursor-not-allowed;
  }
  .btn-secondary {
    @apply inline-flex items-center px-4 py-2 bg-white text-gray-700
           text-sm font-medium rounded-md border border-gray-300
           hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500;
  }
  .input-field {
    @apply block w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm
           text-sm focus:outline-none focus:ring-2 focus:ring-blue-500
           focus:border-blue-500;
  }
  .card {
    @apply bg-white rounded-lg shadow-sm border border-gray-200 p-4;
  }
}
