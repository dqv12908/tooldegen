import { Navbar } from '@/components/Navbar'
import { Hero } from '@/components/Hero'
import { Marketplace } from '@/components/Marketplace'

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-50">
      <Navbar />
      <Hero />
      <Marketplace />
    </main>
  )
} 