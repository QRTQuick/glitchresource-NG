
import { Resource, Category, TechTag } from './types';

export const APP_NAME = 'glitchresource-NG';
export const PRICING_NAIRA = 1500;
export const PRICING_LABEL = '₦1,500 / year';

export const MOCK_RESOURCES: Resource[] = [
  {
    id: '1',
    title: 'Modern Dashboard UI Template',
    description: 'A clean, responsive React dashboard with sidebar navigation and data visualization components.',
    tech: TechTag.REACT,
    category: Category.UI_RESOURCES,
    snippet: 'const Dashboard = () => { return <div className="grid">...</div> }',
    dateAdded: '2024-03-20'
  },
  {
    id: '2',
    title: 'FastAPI + JWT Authentication',
    description: 'Standard boilerplate for secure user authentication using FastAPI and OAuth2 with JWT tokens.',
    tech: TechTag.PYTHON,
    category: Category.BACKEND_RESOURCES,
    snippet: 'app = FastAPI()\n@app.post("/login")\ndef login(): ...',
    dateAdded: '2024-03-22'
  },
  {
    id: '3',
    title: 'Android Clean Architecture Starter',
    description: 'Base project structure for Android using MVVM, Hilt for DI, and Retrofit for networking.',
    tech: TechTag.JAVA,
    category: Category.MOBILE_RESOURCES,
    downloadUrl: '#',
    dateAdded: '2024-03-15'
  },
  {
    id: '4',
    title: 'PostgreSQL User Schema',
    description: 'Optimized SQL schema for handling users, profiles, and subscription tracking.',
    tech: TechTag.SQL,
    category: Category.BACKEND_RESOURCES,
    snippet: 'CREATE TABLE users (id UUID PRIMARY KEY, email VARCHAR(255) UNIQUE);',
    dateAdded: '2024-03-18'
  },
  {
    id: '5',
    title: 'Responsive Landing Page Components',
    description: 'Collection of Tailwind CSS components for hero sections, features, and pricing tables.',
    tech: TechTag.UI,
    category: Category.UI_RESOURCES,
    snippet: '<section class="py-20 bg-white">...</section>',
    dateAdded: '2024-03-25'
  }
];
