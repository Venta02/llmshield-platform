'use client';

import { useState } from 'react';
import { Shield, Zap, Lock, ArrowRight, Github } from 'lucide-react';

export default function HomePage() {
  return (
    <main className="min-h-screen">
      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20 max-w-6xl">
        <div className="text-center space-y-8">
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full glass">
            <Shield className="w-4 h-4 text-primary" />
            <span className="text-sm">AI Security Platform</span>
          </div>

          <h1 className="text-5xl md:text-7xl font-bold leading-tight">
            <span className="gradient-text">LLMShield</span>
          </h1>

          <p className="text-xl md:text-2xl text-gray-300 max-w-3xl mx-auto">
            Find vulnerabilities in your LLM applications
            <br />
            <span className="text-primary-light">before attackers do.</span>
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center pt-8">
            <button className="px-8 py-4 bg-gradient-to-r from-primary to-primary-light rounded-lg font-semibold hover:opacity-90 transition flex items-center justify-center gap-2">
              Start Free Audit
              <ArrowRight className="w-4 h-4" />
            </button>
            <button className="px-8 py-4 glass rounded-lg font-semibold hover:bg-primary/10 transition flex items-center justify-center gap-2">
              <Github className="w-4 h-4" />
              View on GitHub
            </button>
          </div>
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-3 gap-6 mt-24">
          <FeatureCard
            icon={<Shield className="w-8 h-8 text-primary" />}
            title="50+ Attack Tests"
            description="Comprehensive library of prompt injection, jailbreaking, and data extraction attacks"
          />
          <FeatureCard
            icon={<Zap className="w-8 h-8 text-primary" />}
            title="10x Faster Scanner"
            description="Rust-powered scanner engine for high-performance pattern matching"
          />
          <FeatureCard
            icon={<Lock className="w-8 h-8 text-primary" />}
            title="OWASP Compliant"
            description="Aligned with OWASP LLM Top 10 framework for industry-standard testing"
          />
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mt-24">
          <StatCard value="50+" label="Attack Templates" />
          <StatCard value="<10ms" label="Per Scan" />
          <StatCard value="OWASP" label="LLM Top 10" />
          <StatCard value="100%" label="Open Source" />
        </div>
      </section>
    </main>
  );
}

function FeatureCard({ icon, title, description }: any) {
  return (
    <div className="glass rounded-xl p-6 hover:border-primary/50 transition">
      <div className="mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-400">{description}</p>
    </div>
  );
}

function StatCard({ value, label }: { value: string; label: string }) {
  return (
    <div className="glass rounded-xl p-6 text-center">
      <div className="text-3xl md:text-4xl font-bold gradient-text">{value}</div>
      <div className="text-sm text-gray-400 mt-2">{label}</div>
    </div>
  );
}
