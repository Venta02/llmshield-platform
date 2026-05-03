import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'LLMShield - AI Security Platform',
  description: 'Find vulnerabilities in LLM applications before attackers do.',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-background text-white min-h-screen">
        {children}
      </body>
    </html>
  );
}
