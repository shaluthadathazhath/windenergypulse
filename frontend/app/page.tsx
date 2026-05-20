async function getNews() {
  const res = await fetch('http://localhost:8000/api/news', {
    cache: 'no-store'
  })

  return res.json()
}

export default async function HomePage() {
  const news = await getNews()

  return (
    <main style={{ padding: '40px' }}>
      <h1 style={{ fontSize: '48px' }}>
        WindIntel Global
      </h1>

      <p>
        Global Wind Industry Intelligence Dashboard
      </p>

      <div style={{ marginTop: '40px' }}>
        {news.map((item, index) => (
          <div
            key={index}
            style={{
              border: '1px solid #334155',
              padding: '20px',
              borderRadius: '12px',
              marginBottom: '20px'
            }}
          >
            <h2>{item.title}</h2>

            <p>{item.summary}</p>

            <a
              href={item.url}
              target="_blank"
              style={{ color: '#22d3ee' }}
            >
              Read Source
            </a>
          </div>
        ))}
      </div>
    </main>
  )
}