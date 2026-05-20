export const metadata = {
  title: 'WindIntel Global',
  description: 'Global Wind Industry Intelligence'
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body style={{ margin: 0, fontFamily: 'Arial', background: '#0f172a', color: 'white' }}>
        {children}
      </body>
    </html>
  )
}