/**
 * Environment Configuration
 */

const getBaseUrl = () => {
  if (process.env.NEXT_PUBLIC_API_URL) {
    return process.env.NEXT_PUBLIC_API_URL;
  }
  //Default to Flask backend
  return 'http://localhost:5000/api';
};

export const env = {
  api: {
    baseUrl: getBaseUrl(),
    timeout: 30000, // 30 seconds
  },
  isDevelopment: process.env.NODE_ENV === 'development',
  isProduction: process.env.NODE_ENV === 'production',
};

export type Env = typeof env;
