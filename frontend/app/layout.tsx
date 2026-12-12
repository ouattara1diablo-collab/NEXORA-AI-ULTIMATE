import "./globals.css";
import type { Metadata } from "next";
export const metadata: Metadata = { title: "NEXORA AI — Ultimate Game Studio", description: "Create worlds beyond imagination." };
export default function RootLayout({children}:{children:React.ReactNode}) {
  return <html lang="fr"><body>{children}</body></html>;
}
