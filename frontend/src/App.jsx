
import { useState, useEffect } from 'react'
import './App.css'

// const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000'
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'https://ecosort-ai-recycling-intelligence.onrender.com'
const navigation = [
  { section: 'WORKSPACE', items: [
    { id: 'Overview', icon: '◫', label: 'Overview' },
    { id: 'AI Classification', icon: '✧', label: 'AI Classification' },
    { id: 'AI Verification', icon: '◇', label: 'AI Verification' },
  ]},
  { section: 'MANAGEMENT', items: [
  { id: 'Materials', icon: '♧', label: 'Materials' },
  { id: 'Facilities', icon: '⌖', label: 'Facilities' },
  { id: 'Records', icon: '▤', label: 'Records' },
  { id: 'Recycling Requests', icon: '♻', label: 'Recycling Requests' },
]},
  { section: 'SYSTEM', items: [
    { id: 'AI Usage', icon: '◷', label: 'AI Usage' },
  ]},
]

const stats = [
  { label: 'Total classifications', value: '1,284', change: '+12.8%', icon: '✧', color: 'green' },
  { label: 'Recyclable materials', value: '846', change: '+8.4%', icon: '♧', color: 'mint' },
  { label: 'Waste diverted', value: '2.6 tons', change: '+16.2%', icon: '♻', color: 'blue' },
  { label: 'Recovery efficiency', value: '87.5%', change: '+4.6%', icon: '↗', color: 'gold' },
]

const activities = [
  { name: 'Plastic bottle', category: 'Recyclable', type: 'Plastic', date: 'Today, 11:42 AM', status: 'Verified', symbol: '♧' },
  { name: 'Cardboard packaging', category: 'Recyclable', type: 'Paper', date: 'Today, 10:18 AM', status: 'Verified', symbol: '▤' },
  { name: 'Used battery', category: 'Hazardous', type: 'E-waste', date: 'Today, 09:36 AM', status: 'Review required', symbol: '⚡' },
  { name: 'Glass container', category: 'Recyclable', type: 'Glass', date: 'Yesterday', status: 'Verified', symbol: '◇' },
]

function Brand({ compact = false }) {
  return (
    <div className={`brand ${compact ? 'brand-compact' : ''}`}>
      <div className="brand-mark">♻</div>
      <div className="brand-copy">
        <strong>EcoSort<span> AI</span></strong>
        {!compact && <small>SMART WASTE INTELLIGENCE</small>}
      </div>
    </div>
  )
}

function Login({ onLogin }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)

  function submit(event) {
    event.preventDefault()
    onLogin()
  }

  return (
    <main className="login-screen">
      <div className="login-background" />
      <div className="login-overlay" />

      <header className="login-topbar">
        <Brand />
        <span className="login-top-note">A cleaner tomorrow starts today.</span>
      </header>

      <section className="login-content">
        <div className="login-intro">
          <div className="eyebrow"><span /> INTELLIGENT WASTE MANAGEMENT</div>
          <h1>Waste less.<br /><em>Live greener.</em></h1>
          <p>
            Transform waste into opportunity with AI-powered classification,
            intelligent recycling and resource recovery.
          </p>
          <div className="login-feature">
            <span>✦</span>
            <div>
              <strong>Smarter decisions. Sustainable impact.</strong>
              <small>One classification at a time.</small>
            </div>
          </div>
        </div>

        <div className="login-card">
          <div className="login-card-icon">♻</div>
          <div className="login-welcome">WELCOME BACK</div>
          <h2>Sign in to EcoSort</h2>
          <p className="login-subtitle">Access your intelligent waste management workspace.</p>

          <form onSubmit={submit}>
            <label htmlFor="email">Email address</label>
            <div className="login-input-wrap">
              <span>✉</span>
              <input
                id="email"
                type="email"
                placeholder="you@example.com"
                value={email}
                onChange={(event) => setEmail(event.target.value)}
                required
              />
            </div>

            <label htmlFor="password">Password</label>
            <div className="login-input-wrap">
              <span>♙</span>
              <input
                id="password"
                type={showPassword ? 'text' : 'password'}
                placeholder="Enter your password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                required
              />
              <button
                type="button"
                className="password-toggle"
                onClick={() => setShowPassword(!showPassword)}
                aria-label="Toggle password visibility"
              >
                {showPassword ? 'Hide' : 'Show'}
              </button>
            </div>

            <button className="login-submit" type="submit">
              Enter dashboard <span>→</span>
            </button>
          </form>

          <div className="login-demo-note">
            <span>ⓘ</span> Frontend preview mode — authentication will be connected later.
          </div>
          <div className="login-secure">♧ &nbsp; BUILDING A GREENER FUTURE</div>
        </div>
      </section>

      <footer className="login-footer">
        <span>© 2026 EcoSort AI</span>
        <span>Intelligence for a sustainable planet <b>✦</b></span>
      </footer>
    </main>
  )
}

function Sidebar({ activePage, setActivePage, onLogout }) {
  return (
    <aside className="sidebar">
      <div className="sidebar-brand"><Brand /></div>

      <div className="workspace-label">WORKSPACE</div>
      <div className="workspace-switch">
        <div className="workspace-avatar">E</div>
        <div><strong>EcoSort Workspace</strong><small>Environment · Admin</small></div>
        <span className="workspace-chevron">⌄</span>
      </div>

      <nav className="side-navigation">
        {navigation.map((group) => (
          <div className="nav-group" key={group.section}>
            <div className="nav-heading">{group.section}</div>
            {group.items.map((item) => (
              <button
                key={item.id}
                className={`nav-link ${activePage === item.id ? 'active' : ''}`}
                onClick={() => setActivePage(item.id)}
              >
                <span className="nav-icon">{item.icon}</span>
                {item.label}
                {item.id === 'AI Classification' && <span className="nav-new">AI</span>}
              </button>
            ))}
          </div>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <div className="sidebar-tip">
          <div className="tip-icon">🌱</div>
          <strong>Small actions, big impact.</strong>
          <p>Every correctly sorted item brings us closer to a cleaner planet.</p>
        </div>
        <div className="profile-row">
          <div className="profile-avatar">EA</div>
          <div className="profile-info"><strong>EcoSort Admin</strong><small>Administrator</small></div>
          <button className="logout-button" onClick={onLogout} title="Sign out">↪</button>
        </div>
      </div>
    </aside>
  )
}


function Overview({ setActivePage }) {
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    loadDashboard()
  }, [])

  async function loadDashboard() {
    try {
      setLoading(true)
      setError('')

      const response = await fetch(`${API_BASE_URL}/waste/`)

      if (!response.ok) {
        throw new Error('Unable to load dashboard records')
      }

      const data = await response.json()
      setRecords(Array.isArray(data) ? data : [])
    } catch (err) {
      setError(err.message || 'Backend connection failed')
    } finally {
      setLoading(false)
    }
  }

  const totalRecords = records.length
  const classifiedRecords = records.filter(r => r.classification).length
  const verifiedRecords = records.filter(
    r => r.verification_status?.toLowerCase() === 'verified'
  ).length

  const totalWeight = records.reduce(
    (sum, r) => sum + (Number(r.quantity_kg) || 0), 0
  )

  const formatWeight = totalWeight >= 1000
    ? `${(totalWeight / 1000).toFixed(2)} tons`
    : `${totalWeight.toFixed(2)} kg`

  function getMaterial(record) {
    const value = (record.classification || '').toLowerCase()

    if (/plastic|polymer|styrofoam/.test(value)) return 'Plastic'
    if (/paper|cardboard|carton/.test(value)) return 'Paper'
    if (/glass/.test(value)) return 'Glass'
    if (/metal|aluminium|aluminum|steel|iron|copper/.test(value)) return 'Metal'
    if (/electronic|battery|circuit|e-waste/.test(value)) return 'E-waste'
    if (/organic|food|wood|garden/.test(value)) return 'Organic'

    return 'Other'
  }

  const materialColors = {
    Plastic: '#398b68',
    Paper: '#86ad75',
    Glass: '#5b9da0',
    Metal: '#c5a45d',
    'E-waste': '#9b83b8',
    Organic: '#b18a5d',
    Other: '#82918a',
  }

  const materialCounts = {}
  records.filter(r => r.classification).forEach(record => {
    const material = getMaterial(record)
    materialCounts[material] = (materialCounts[material] || 0) + 1
  })

  const materialEntries = Object.entries(materialCounts)
    .sort((a, b) => b[1] - a[1])

  const materialTotal = materialEntries.reduce(
    (sum, item) => sum + item[1], 0
  )

  let currentAngle = 0
  const donutGradient = materialTotal
    ? materialEntries.map(([name, count]) => {
        const start = currentAngle
        currentAngle += (count / materialTotal) * 100
        return `${materialColors[name]} ${start}% ${currentAngle}%`
      }).join(', ')
    : '#dce5df 0% 100%'

  const now = new Date()
  const weekDays = []

  for (let i = 6; i >= 0; i--) {
    const day = new Date(now)
    day.setHours(0, 0, 0, 0)
    day.setDate(day.getDate() - i)

    const count = records.filter(record => {
      const created = new Date(record.created_at)
      return created.toDateString() === day.toDateString()
    }).length

    weekDays.push({
      label: day.toLocaleDateString('en-US', { weekday: 'short' }),
      count,
    })
  }

  const maxDailyCount = Math.max(1, ...weekDays.map(d => d.count))

  const recentRecords = [...records]
    .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
    .slice(0, 5)

  const stats = [
    {
      label: 'Total waste records',
      value: totalRecords.toLocaleString(),
      icon: '♧',
      color: 'green',
    },
    {
      label: 'Classified records',
      value: classifiedRecords.toLocaleString(),
      icon: '✧',
      color: 'mint',
    },
    {
      label: 'Total waste recorded',
      value: formatWeight,
      icon: '♻',
      color: 'blue',
    },
    {
      label: 'Verified records',
      value: verifiedRecords.toLocaleString(),
      icon: '✓',
      color: 'gold',
    },
  ]

  function formatRecordDate(value) {
    if (!value) return '—'

    return new Date(value).toLocaleString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  return (
    <>
      <div className="welcome-banner">
        <div>
          <div className="banner-eyebrow">YOUR SUSTAINABILITY OVERVIEW</div>
          <h2>Making every resource count. <span>🌿</span></h2>
          <p>Monitor waste classification, recycling performance and resource recovery from one place.</p>
          <button onClick={() => setActivePage('AI Classification')} className="banner-button">
            Start classification <span>→</span>
          </button>
        </div>
        <div className="banner-art">
          <div className="banner-orbit orbit-one" />
          <div className="banner-orbit orbit-two" />
          <div className="banner-leaf">🌳</div>
          <div className="banner-mini-card">
            <span>♻</span>
            <div>
              <strong>{verifiedRecords}</strong>
              <small>Verified records</small>
            </div>
          </div>
        </div>
      </div>

      <div className="section-heading">
        <div>
          <h3>Platform overview</h3>
          <p>Live statistics from your waste management database</p>
        </div>
        <button className="text-button" onClick={loadDashboard}>
          ↻ Refresh
        </button>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <div className="stats-grid">
        {stats.map(stat => (
          <article className="stat-card" key={stat.label}>
            <div className="stat-top">
              <span>{stat.label}</span>
              <div className={`stat-icon ${stat.color}`}>{stat.icon}</div>
            </div>
            <div className="stat-value">
              {loading ? '...' : stat.value}
            </div>
            <div className="stat-bottom">
              <span className="stat-change">Live database</span>
            </div>
          </article>
        ))}
      </div>

      <div className="dashboard-columns">
        <section className="panel performance-panel">
          <div className="panel-heading">
            <div>
              <h3>Waste classification activity</h3>
              <p>Records created over the last seven days</p>
            </div>
            <span className="chart-legend"><i /> Records</span>
          </div>

          <div className="chart-area">
            <div className="chart-y-labels">
              <span>{maxDailyCount}</span>
              <span>{Math.ceil(maxDailyCount * 0.66)}</span>
              <span>{Math.ceil(maxDailyCount * 0.33)}</span>
              <span>0</span>
            </div>
            <div className="chart-main">
              <div className="chart-grid-lines"><i /><i /><i /><i /></div>
              <div className="bar-chart">
                {weekDays.map((day, index) => (
                  <div className="bar-column" key={index}>
                    <div
                      className="bar-value"
                      style={{
                        height: `${day.count ? Math.max(4, (day.count / maxDailyCount) * 100) : 0}%`
                      }}
                      title={`${day.count} records`}
                    />
                    <small>{day.label}</small>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>

        <section className="panel recovery-panel">
          <div className="panel-heading">
            <div>
              <h3>Recorded material mix</h3>
              <p>Distribution by classified material</p>
            </div>
            <span className="more-dots">···</span>
          </div>

          <div className="recovery-content">
            <div
              className="donut-chart"
              style={{ background: `conic-gradient(${donutGradient})` }}
            >
              <div>
                <strong>{classifiedRecords}</strong>
                <small>Classified</small>
              </div>
            </div>

            <div className="recovery-legend">
              {materialEntries.length ? materialEntries.map(([name, count]) => (
                <div key={name}>
                  <i style={{ background: materialColors[name] }} />
                  <span>{name}</span>
                  <strong>
                    {materialTotal
                      ? `${Math.round(count / materialTotal * 100)}%`
                      : '0%'}
                  </strong>
                </div>
              )) : <p>No classified records yet.</p>}
            </div>
          </div>
        </section>
      </div>

      <section className="panel activity-panel">
        <div className="panel-heading">
          <div>
            <h3>Recent classifications</h3>
            <p>Latest waste records saved in the database</p>
          </div>
          <button className="text-button" onClick={() => setActivePage('Records')}>
            View all records →
          </button>
        </div>

        <div className="table-scroll">
          <table>
            <thead>
              <tr>
                <th>WASTE ITEM</th>
                <th>CATEGORY</th>
                <th>MATERIAL</th>
                <th>DATE</th>
                <th>STATUS</th>
              </tr>
            </thead>
            <tbody>
              {recentRecords.map(record => {
                const material = getMaterial(record)
                const status = record.verification_status || 'pending'
                const verified = status.toLowerCase() === 'verified'

                return (
                  <tr key={record.id}>
                    <td>
                      <span className="item-symbol">♻</span>
                      <strong>
                        {record.classification || record.description || `Record #${record.id}`}
                      </strong>
                    </td>
                    <td>{record.classification ? 'Classified' : 'Unclassified'}</td>
                    <td>{record.classification ? material : '—'}</td>
                    <td>{formatRecordDate(record.created_at)}</td>
                    <td>
                      <span className={`status ${verified ? 'verified' : 'review'}`}>
                        <i />{status}
                      </span>
                    </td>
                  </tr>
                )
              })}

              {!loading && recentRecords.length === 0 && (
                <tr>
                  <td colSpan="5">No waste records have been saved yet.</td>
                </tr>
              )}

              {loading && (
                <tr>
                  <td colSpan="5">Loading database records...</td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </section>

      <div className="dashboard-footnote">
        ♧ &nbsp; Together for a cleaner, more sustainable future.
      </div>
    </>
  )
}


function ClassificationPage({ onClassificationComplete }) {
  const [mode, setMode] = useState('image')
  const [description, setDescription] = useState('')
  const [selectedImage, setSelectedImage] = useState(null)
  const [selectedProvider, setSelectedProvider] = useState('all')
  const [previewUrl, setPreviewUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [textResult, setTextResult] = useState(null)
  const [imageResult, setImageResult] = useState(null)
  const [itemQuantities, setItemQuantities] = useState({})
  const [savingRecords, setSavingRecords] = useState(false)
  const [saveMessage, setSaveMessage] = useState('')
  const [location, setLocation] = useState('')
  const [matchingFacilities, setMatchingFacilities] = useState([])
  const [facilityLookupLoading, setFacilityLookupLoading] = useState(false)
  const [facilityLookupMessage, setFacilityLookupMessage] = useState('')

  useEffect(() => {
    if (!selectedImage) {
      setPreviewUrl('')
      return undefined
    }

    const objectUrl = URL.createObjectURL(selectedImage)
    setPreviewUrl(objectUrl)

    return () => URL.revokeObjectURL(objectUrl)
  }, [selectedImage])

  function handleImageChange(event) {
    const file = event.target.files?.[0]
    setError('')
    setImageResult(null)

    if (!file) {
      setSelectedImage(null)
      return
    }

    const allowedTypes = ['image/jpeg', 'image/png', 'image/webp']

    if (!allowedTypes.includes(file.type)) {
      setError('Please select a JPG, PNG or WebP image.')
      event.target.value = ''
      setSelectedImage(null)
      return
    }

    if (file.size > 8 * 1024 * 1024) {
      setError('Image size must be 8 MB or less.')
      event.target.value = ''
      setSelectedImage(null)
      return
    }

    setSelectedImage(file)
  }

  async function findFacilitiesForLocation(searchLocation) {
    const query = searchLocation.trim()
    setMatchingFacilities([])
    setFacilityLookupMessage('')

    if (!query) {
      setFacilityLookupMessage('Enter your location or address above to find registered recycling facilities.')
      return
    }

    setFacilityLookupLoading(true)
    try {
      const response = await fetch(`${API_BASE_URL}/facilities/`)
      const payload = await response.json().catch(() => [])
      if (!response.ok || !Array.isArray(payload)) {
        throw new Error('Facility directory is temporarily unavailable.')
      }

      const normalizedQuery = query.toLowerCase().replace(/\s+/g, ' ').trim()
      const matches = payload.filter((facility) => {
        if (facility.is_active === false) return false
        const address = `${facility.city || ''} ${facility.address || ''}`.toLowerCase().replace(/\s+/g, ' ')
        const queryParts = normalizedQuery.split(/[ ,]+/).filter((part) => part.length > 1)
        return address.includes(normalizedQuery) || queryParts.length > 0 && queryParts.every((part) => address.includes(part))
      })

      setMatchingFacilities(matches)
      setFacilityLookupMessage(matches.length
        ? `Found ${matches.length} active registered facility/facilities matching your entered location.`
        : 'No active registered facility matches this location in the current database. You can update the location or add a facility in the Facilities section.')
    } catch (lookupError) {
      setFacilityLookupMessage(lookupError.message || 'Could not load registered facilities.')
    } finally {
      setFacilityLookupLoading(false)
    }
  }

  async function saveImageRecords() {
    if (!imageResult?.detected_items?.length) return

    setError('')
    setSaveMessage('')

    const missingQuantity = imageResult.detected_items.findIndex((item, index) => {
      const value = Number(itemQuantities[index])
      return !Number.isFinite(value) || value <= 0
    })

    if (missingQuantity !== -1) {
      setError(`Enter a valid weight greater than 0 kg for item ${missingQuantity + 1}.`)
      return
    }

    const records = imageResult.detected_items.map((item, index) => ({
      input_type: 'image',
      description: `${imageResult.scene_summary || 'Waste identified from uploaded photograph'}. ${item.material_name}: ${item.reason}`,
      quantity_kg: Number(itemQuantities[index]),
      classification: item.material_name,
      confidence_score: Number(item.confidence_score),
      verification_status: 'pending',
    }))

    setSavingRecords(true)

    try {
      const response = await fetch(`${API_BASE_URL}/waste/bulk`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ records }),
      })

      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        const detail = payload.detail
        throw new Error(
          typeof detail === 'string'
            ? detail
            : detail?.message || `Could not save records (${response.status})`
        )
      }

      const savedCount = Array.isArray(payload) ? payload.length : records.length
      setSaveMessage(`Successfully saved ${savedCount} waste record(s) to the database.`)
    } catch (saveError) {
      setError(saveError instanceof TypeError
        ? 'Cannot connect to the backend. Check that FastAPI is running.'
        : saveError.message || 'Unable to save waste records.')
    } finally {
      setSavingRecords(false)
    }
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError('')
    setTextResult(null)
    setImageResult(null)
    setMatchingFacilities([])
    setFacilityLookupMessage('')

    if (mode === 'image' && !selectedImage) {
      setError('Please upload a waste photograph first.')
      return
    }

    if (mode === 'text' && description.trim().length < 3) {
      setError('Please enter at least 3 characters describing the waste.')
      return
    }

    setLoading(true)

    try {
      let response

      if (mode === 'image') {
        const formData = new FormData()
        formData.append('file', selectedImage)

        response = await fetch(`${API_BASE_URL}/ai/classify-image`, {
          method: 'POST',
          body: formData,
        })
      } else {
        response = await fetch(`${API_BASE_URL}/ai/classify`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
          description: description.trim(),
          provider: selectedProvider,
        }),
        })
      }

      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        const detail = payload.detail
        const message = typeof detail === 'string'
          ? detail
          : detail?.message || payload.message || `Request failed (${response.status})`
        throw new Error(message)
      }

      if (!payload.success || !payload.data) {
        throw new Error('The backend returned an unexpected classification response.')
      }

      if (mode === 'image') {
        if (!Array.isArray(payload.data.detected_items)) {
          throw new Error('The image API did not return a detected_items list.')
        }
        setImageResult(payload.data)
        await findFacilitiesForLocation(location)
      } else {
        setTextResult(payload.data)
        onClassificationComplete(payload.data)
        await findFacilitiesForLocation(location)
      }
    } catch (requestError) {
      setError(
        requestError instanceof TypeError
          ? 'Cannot connect to the EcoSort AI backend. Make sure FastAPI is running at http://127.0.0.1:8000.'
          : requestError.message || 'Classification failed. Please try again.'
      )
    } finally {
      setLoading(false)
    }
  }

  const classification = textResult?.final_classification
  const confidence = typeof classification?.confidence_score === 'number'
    ? `${(classification.confidence_score * 100).toFixed(1)}%`
    : '—'

  return (
    <div className="feature-page">
      <section className="panel classify-panel">
        <div className="feature-heading">
          <div className="feature-icon">✧</div>
          <div>
            <div className="banner-eyebrow">ECOSORT AI WASTE INTELLIGENCE</div>
            <h2>Classify your waste</h2>
            <p>Upload a waste photograph or describe a material to receive AI-powered recycling guidance.</p>
          </div>
        </div>

        <div className="form-meta" style={{ marginTop: 20, gap: 12 }}>
          <button
            type="button"
            className={mode === 'image' ? 'classify-submit' : 'text-button'}
            onClick={() => { setMode('image'); setError(''); setTextResult(null); setImageResult(null) }}
            disabled={loading}
          >
            📷 Image classification
          </button>
          <button
            type="button"
            className={mode === 'text' ? 'classify-submit' : 'text-button'}
            onClick={() => { setMode('text'); setError(''); setTextResult(null); setImageResult(null) }}
            disabled={loading}
          >
            Text classification
          </button>
        </div>

        <div className="classification-form" style={{ marginTop: 18 }}>
          <label htmlFor="waste-location">Location / Address</label>
          <input
            id="waste-location"
            type="text"
            value={location}
            onChange={(event) => setLocation(event.target.value)}
            placeholder="Enter your area, city or full address"
            maxLength={250}
            disabled={loading}
          />
          <div className="form-meta">
            <span>Used only to match facilities registered in EcoSort.</span>
            <span>Manual entry</span>
          </div>
        </div>

        <form className="classification-form" onSubmit={handleSubmit}>
          {mode === 'image' ? (
            <>
              <label htmlFor="waste-image">Upload waste photograph</label>
              <input
                id="waste-image"
                type="file"
                accept="image/jpeg,image/png,image/webp"
                onChange={handleImageChange}
                disabled={loading}
              />
              <div className="form-meta">
                <span>Supported formats: JPG, PNG and WebP</span>
                <span>Maximum size: 8 MB</span>
              </div>

              {previewUrl && (
                <div style={{ marginTop: 20 }}>
                  <h3>Image preview</h3>
                  <img
                    src={previewUrl}
                    alt="Selected waste photograph"
                    style={{
                      display: 'block',
                      width: '100%',
                      maxWidth: 480,
                      maxHeight: 320,
                      objectFit: 'contain',
                      borderRadius: 14,
                      marginTop: 12,
                      background: '#edf5ef',
                    }}
                  />
                  <p style={{ marginTop: 8 }}>{selectedImage?.name}</p>
                </div>
              )}
            </>
          ) : (
              <>
                <label htmlFor="ai-provider">Select AI Model</label>
                <select
                  id="ai-provider"
                  value={selectedProvider}
                  onChange={(event) => setSelectedProvider(event.target.value)}
                  disabled={loading}
                >
                  <option value="all">All Models (Multi-model)</option>
                  <option value="gemini">Google Gemini</option>
                  <option value="groq">Groq</option>
                  <option value="openrouter">OpenRouter</option>
                </select>

                <label htmlFor="waste-description">Waste description</label>
              <textarea
                id="waste-description"
                value={description}
                onChange={(event) => setDescription(event.target.value)}
                placeholder="Example: A used plastic water bottle that is empty and clean..."
                maxLength={1000}
                rows={5}
                required
              />
              <div className="form-meta">
                <span>Be specific about the material and its condition.</span>
                <span>{description.length}/1000</span>
              </div>
            </>
          )}

          {error && <div className="api-error" role="alert">⚠ {error}</div>}

          <button className="classify-submit" type="submit" disabled={loading}>
            {loading
              ? <><span className="loading-spinner" /> Analysing waste with AI...</>
              : <>Classify Waste <span>→</span></>}
          </button>
        </form>

        <div className="api-capability-note">
          <span>ⓘ</span>
          Image classification uses the Groq vision endpoint. Text classification uses the existing multi-provider workflow.
        </div>
      </section>

      {imageResult && (
        <section className="classification-results">
          <div className="section-heading result-section-heading">
            <div>
              <h3>Image classification results</h3>
              <p>{imageResult.detected_items.length} waste item(s) identified from your photograph.</p>
            </div>
            <span className="verification-pill is-verified">✓ Image analysed</span>
          </div>

          <section className="panel">
            <div className="panel-heading">
              <div>
                <h3>Scene summary</h3>
                <p>AI interpretation of the uploaded photograph</p>
              </div>
            </div>
            <p>{imageResult.scene_summary}</p>
          </section>

          <div className="result-summary-grid">
            <div className="panel mini-result-card">
              <span>DETECTED ITEMS</span>
              <strong>{imageResult.detected_items.length}</strong>
              <small>Identified materials</small>
            </div>
            <div className="panel mini-result-card">
              <span>RECYCLABLE ITEMS</span>
              <strong>{imageResult.detected_items.filter((item) => item.recyclable).length}</strong>
              <small>Marked recyclable by AI</small>
            </div>
            <div className="panel mini-result-card">
              <span>HAZARDOUS ITEMS</span>
              <strong>{imageResult.detected_items.filter((item) => item.hazardous).length}</strong>
              <small>Flagged for careful handling</small>
            </div>
          </div>

          <div className="section-heading">
            <div>
              <h3>Detected waste materials</h3>
              <p>Individual classifications and recycling guidance</p>
            </div>
          </div>

          <div className="result-detail-grid">
            {imageResult.detected_items.map((item, index) => (
              <article className="panel result-detail" key={`${item.material_name}-${index}`} style={{ padding: 20 }}>
                <div className="result-topline">
                  <div>
                    <span className="result-kicker">DETECTED MATERIAL #{index + 1}</span>
                    <h3>{item.material_name}</h3>
                    <span className="category-chip">{item.category}</span>
                  </div>
                  <div className="confidence-block">
                    <strong>{(Number(item.confidence_score) * 100).toFixed(1)}%</strong>
                    <span>AI confidence estimate</span>
                  </div>
                </div>

                <div className="result-flags">
                  <span className={item.recyclable ? 'flag-positive' : 'flag-neutral'}>
                    {item.recyclable ? '♻ Recyclable' : 'Not marked recyclable'}
                  </span>
                  <span className={item.hazardous ? 'flag-danger' : 'flag-positive'}>
                    {item.hazardous ? '⚠ Hazardous' : 'No hazardous flag'}
                  </span>
                </div>

                <div className="result-detail-grid">
                  <div className="result-detail">
                    <span>RECOMMENDED ACTION</span>
                    <p>{item.recommended_action}</p>
                  </div>
                  <div className="result-detail">
                    <span>SAFE HANDLING</span>
                    <p>{item.handling_instructions}</p>
                  </div>
                  <div className="result-detail result-detail-wide">
                    <span>WHY THIS WAS IDENTIFIED</span>
                    <p>{item.reason}</p>
                  </div>
                </div>
              </article>
            ))}
          </div>

          <section className="panel" style={{ padding: 20, marginTop: 20 }}>
            <div className="panel-heading">
              <div>
                <h3>Save detected materials to Records</h3>
                <p>Enter the measured weight for each material. The AI cannot reliably determine weight from a photograph.</p>
              </div>
            </div>

            <div style={{ display: 'grid', gap: 14, marginTop: 16 }}>
              {imageResult.detected_items.map((item, index) => (
                <label key={`weight-${index}`} style={{ display: 'grid', gap: 6 }}>
                  <span>{item.material_name} — quantity in kg</span>
                  <input
                    type="number"
                    min="0.01"
                    step="0.01"
                    placeholder="Enter measured weight (e.g. 0.25)"
                    value={itemQuantities[index] || ''}
                    onChange={(event) => setItemQuantities((current) => ({
                      ...current,
                      [index]: event.target.value,
                    }))}
                    disabled={savingRecords}
                  />
                </label>
              ))}
            </div>

            {saveMessage && (
              <div className="api-success" role="status" style={{ marginTop: 16 }}>
                ✓ {saveMessage}
              </div>
            )}

            <button
              type="button"
              className="classify-submit"
              onClick={saveImageRecords}
              disabled={savingRecords}
              style={{ marginTop: 18 }}
            >
              {savingRecords ? 'Saving records...' : 'Save all materials to Records →'}
            </button>
          </section>

          <div className="api-capability-note">
            <span>ⓘ</span>
            Confidence values are AI estimates, not independently verified accuracy measurements. Saved image classifications remain pending review.
          </div>
        </section>
      )}

      {textResult && (
        <section className="classification-results">
          <div className="section-heading result-section-heading">
            <div>
              <h3>Text classification result</h3>
              <p>Live response received from the EcoSort AI backend</p>
            </div>
            <span className={`verification-pill ${textResult.verification?.verification_status === 'verified' ? 'is-verified' : 'needs-review'}`}>
              {textResult.verification?.verification_status === 'verified' ? '✓ Verified' : 'Review recommended'}
            </span>
          </div>

          {classification ? (
            <div className="panel final-result-card">
              <div className="result-topline">
                <div>
                  <span className="result-kicker">IDENTIFIED MATERIAL</span>
                  <h2>{classification.material_name}</h2>
                  <span className="category-chip">{classification.category}</span>
                </div>
                <div className="confidence-block">
                  <strong>{confidence}</strong>
                  <span>AI confidence</span>
                </div>
              </div>

              <div className="result-flags">
                <span className={classification.recyclable ? 'flag-positive' : 'flag-neutral'}>
                  {classification.recyclable ? '♻ Recyclable' : 'Not marked recyclable'}
                </span>
                <span className={classification.hazardous ? 'flag-danger' : 'flag-positive'}>
                  {classification.hazardous ? '⚠ Hazardous material' : 'No hazardous flag'}
                </span>
              </div>

              <div className="result-detail-grid">
                <article className="result-detail">
                  <span>RECOMMENDED ACTION</span>
                  <p>{classification.recommended_action}</p>
                </article>
                <article className="result-detail">
                  <span>HANDLING INSTRUCTIONS</span>
                  <p>{classification.handling_instructions}</p>
                </article>
                <article className="result-detail result-detail-wide">
                  <span>WHY THIS CLASSIFICATION?</span>
                  <p>{classification.reason}</p>
                </article>
              </div>
            </div>
          ) : (
            <div className="panel review-result-card">
              <strong>No final classification was selected.</strong>
              <p>Review the provider agreement before acting on this item.</p>
            </div>
          )}

          <div className="result-summary-grid">
            <div className="panel mini-result-card">
              <span>SUCCESSFUL PROVIDERS</span>
              <strong>{textResult.successful_providers?.length ?? 0} / 3</strong>
              <small>{textResult.successful_providers?.join(', ') || 'No provider succeeded'}</small>
            </div>
            <div className="panel mini-result-card">
              <span>VERIFICATION AGREEMENT</span>
              <strong>
                {textResult.verification?.agreement_percentage ?? '—'}
                {textResult.verification?.agreement_percentage != null ? '%' : ''}
              </strong>
              <small>{textResult.verification?.verification_status || 'Unavailable'}</small>
            </div>
            <div className="panel mini-result-card">
              <span>RECYCLING RULES</span>
              <strong>{textResult.business_rules_applied ? 'Applied' : 'Not applied'}</strong>
              <small>Deterministic backend rules</small>
            </div>
          </div>

          {textResult.safety_override && (
            <div className="safety-override-panel">
              <strong>⚠ Hazardous-waste safety override</strong>
              <p>{textResult.safety_override.reason}</p>
            </div>
          )}

          {textResult.failed_providers?.length > 0 && (
            <div className="provider-warning">
              <strong>Provider availability notice</strong>
              <p>These providers did not return a result: {textResult.failed_providers.join(', ')}.</p>
            </div>
          )}
        </section>
      )}

      {(imageResult || textResult) && (
        <section className="panel" style={{ marginTop: 20, padding: 22 }}>
          <div className="panel-heading">
            <div>
              <h3>Nearby registered recycling facilities</h3>
              <p>Results are matched by the city/address text you entered—not GPS or live distance.</p>
            </div>
            <button type="button" className="text-button" onClick={() => findFacilitiesForLocation(location)} disabled={facilityLookupLoading}>
              {facilityLookupLoading ? 'Searching...' : '↻ Search again'}
            </button>
          </div>
          {facilityLookupMessage && <p style={{ marginTop: 12 }}>{facilityLookupMessage}</p>}
          {matchingFacilities.length > 0 && (
            <div className="result-detail-grid" style={{ marginTop: 14 }}>
              {matchingFacilities.map((facility) => (
                <article className="result-detail" key={facility.id} style={{ padding: 16, borderRadius: 12 }}>
                  <h3>{facility.name}</h3>
                  <p>{facility.address}, {facility.city}</p>
                  {facility.contact_number && <p>Contact: {facility.contact_number}</p>}
                  <p>Available capacity: {Number(facility.available_capacity_kg ?? 0).toLocaleString()} kg</p>
                  <div className="result-flags">
                    <span className={facility.verified ? 'flag-positive' : 'flag-neutral'}>
                      {facility.verified ? '✓ Verified facility' : 'Verification pending'}
                    </span>
                    <span className="flag-positive">Active</span>
                  </div>
                </article>
              ))}
            </div>
          )}
          <div className="api-capability-note" style={{ marginTop: 12 }}>
            <span>ⓘ</span> Only facilities already saved in your database are shown. A location match does not guarantee material acceptance or geographic proximity.
          </div>
        </section>
      )}
    </div>
  )
}
function VerificationPage({ lastClassification, onGoToClassification }) {
  if (!lastClassification) {
    return (
      <section className="placeholder-panel panel">
        <div className="placeholder-icon">◇</div>
        <div className="banner-eyebrow">MULTI-MODEL VALIDATION</div>
        <h2>No verification result yet</h2>
        <p>Run a waste classification first. Its Gemini, Groq and OpenRouter verification summary will appear here.</p>
        <button className="classify-submit verification-start" onClick={onGoToClassification}>
          Start classification <span>→</span>
        </button>
      </section>
    )
  }

  const verification = lastClassification.verification || {}
  const successful = lastClassification.successful_providers || []
  const failed = lastClassification.failed_providers || []

  return (
    <div className="feature-page">
      <section className="panel verification-overview">
        <div className="feature-heading">
          <div className="feature-icon">◇</div>
          <div>
            <div className="banner-eyebrow">INDEPENDENT PROVIDER CHECK</div>
            <h2>AI verification summary</h2>
            <p>Verification details from your most recent classification.</p>
          </div>
        </div>

        <div className="verification-metrics">
          <div>
            <span>VERIFICATION STATUS</span>
            <strong>{verification.verification_status || 'Unavailable'}</strong>
          </div>
          <div>
            <span>AGREEMENT</span>
            <strong>
              {verification.agreement_percentage ?? '—'}
              {verification.agreement_percentage != null ? '%' : ''}
            </strong>
          </div>
          <div>
            <span>PROVIDERS AVAILABLE</span>
            <strong>{verification.providers_count ?? successful.length} / 3</strong>
          </div>
        </div>

        <div className="provider-status-list">
          {['Gemini', 'Groq', 'OpenRouter'].map((provider) => {
            const available = successful.includes(provider)

            return (
              <div className="provider-status-row" key={provider}>
                <span className="provider-avatar">
                  {provider === 'Gemini' ? 'G' : provider === 'Groq' ? 'Gr' : 'Or'}
                </span>
                <div>
                  <strong>{provider}</strong>
                  <small>{available ? 'Returned a valid classification' : 'No valid result returned'}</small>
                </div>
                <span className={available ? 'provider-state provider-ok' : 'provider-state provider-failed'}>
                  {available ? 'Available' : 'Unavailable'}
                </span>
              </div>
            )
          })}
        </div>

        {failed.length > 0 && (
          <p className="provider-footnote">Failed providers: {failed.join(', ')}</p>
        )}

        <p className="provider-footnote">
          The current API returns the verification summary and provider availability,
          but does not expose each provider's individual classification in its response.
        </p>
      </section>
    </div>
  )
}

// MATERIALS MANAGEMENT — CONNECTED TO FASTAPI

function MaterialsPage() {
  const [materials, setMaterials] = useState([])
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [search, setSearch] = useState('')
  const [showForm, setShowForm] = useState(false)

  const [formData, setFormData] = useState({
    name: '',
    category: '',
    recyclable: false,
    hazardous: false,
    recycling_instructions: '',
  })

  async function loadMaterials() {
    setLoading(true)
    setError('')

    try {
      const response = await fetch(`${API_BASE_URL}/materials/`)
      const payload = await response.json().catch(() => [])

      if (!response.ok) {
        throw new Error(payload.detail || `Failed to load materials (${response.status})`)
      }

      if (!Array.isArray(payload)) {
        throw new Error('Unexpected response received from the materials API.')
      }

      setMaterials(payload)
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to load materials.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadMaterials()
  }, [])

  function updateField(event) {
    const { name, value, type, checked } = event.target

    setFormData((previous) => ({
      ...previous,
      [name]: type === 'checkbox' ? checked : value,
    }))
  }

  async function handleAddMaterial(event) {
    event.preventDefault()
    setError('')
    setSuccess('')

    if (formData.name.trim().length < 2 || formData.category.trim().length < 2) {
      setError('Material name and category must contain at least 2 characters.')
      return
    }

    setSubmitting(true)

    try {
      const response = await fetch(`${API_BASE_URL}/materials/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: formData.name.trim(),
          category: formData.category.trim(),
          recyclable: formData.recyclable,
          hazardous: formData.hazardous,
          recycling_instructions: formData.recycling_instructions.trim() || null,
        }),
      })

      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        throw new Error(
          typeof payload.detail === 'string'
            ? payload.detail
            : `Unable to create material (${response.status})`
        )
      }

      setSuccess(`"${payload.name}" was added successfully.`)
      setFormData({
        name: '',
        category: '',
        recyclable: false,
        hazardous: false,
        recycling_instructions: '',
      })
      setShowForm(false)
      await loadMaterials()
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to add material.'
      )
    } finally {
      setSubmitting(false)
    }
  }

  const filteredMaterials = materials.filter((material) => {
    const term = search.toLowerCase()
    return (
      material.name?.toLowerCase().includes(term) ||
      material.category?.toLowerCase().includes(term)
    )
  })

  return (
    <div className="feature-page">
      <section className="panel">
        <div className="feature-heading">
          <div className="feature-icon">♧</div>
          <div>
            <div className="banner-eyebrow">ECOSORT AI WORKSPACE</div>
            <h2>Material management</h2>
            <p>Manage material categories, recycling properties and handling guidance.</p>
          </div>
        </div>

        <div className="section-heading">
          <div>
            <h3>Material inventory</h3>
            <p>{materials.length} material record(s) in the database</p>
          </div>
          <div>
            <button className="text-button" type="button" onClick={loadMaterials} disabled={loading}>
              ↻ Refresh
            </button>
            {' '}
            <button
              className="classify-submit"
              type="button"
              onClick={() => {
                setShowForm(!showForm)
                setError('')
                setSuccess('')
              }}
            >
              {showForm ? 'Cancel' : '+ Add material'}
            </button>
          </div>
        </div>

        {error && <div className="api-error" role="alert">⚠ {error}</div>}
        {success && <div className="api-capability-note" role="status">✓ {success}</div>}

        {showForm && (
          <form className="classification-form" onSubmit={handleAddMaterial}>
            <h3>Add a new material</h3>

            <label htmlFor="material-name">Material name</label>
            <input
              id="material-name"
              name="name"
              value={formData.name}
              onChange={updateField}
              placeholder="Example: Plastic"
              minLength={2}
              maxLength={100}
              required
            />

            <label htmlFor="material-category">Category</label>
            <input
              id="material-category"
              name="category"
              value={formData.category}
              onChange={updateField}
              placeholder="Example: Plastic"
              minLength={2}
              maxLength={50}
              required
            />

            <label htmlFor="material-instructions">Recycling instructions</label>
            <textarea
              id="material-instructions"
              name="recycling_instructions"
              value={formData.recycling_instructions}
              onChange={updateField}
              placeholder="Enter recycling and handling instructions..."
              rows={3}
            />

            <div className="form-meta">
              <label>
                <input type="checkbox" name="recyclable" checked={formData.recyclable} onChange={updateField} />
                Recyclable
              </label>
              <label>
                <input type="checkbox" name="hazardous" checked={formData.hazardous} onChange={updateField} />
                Hazardous
              </label>
            </div>

            <button className="classify-submit" type="submit" disabled={submitting}>
              {submitting ? 'Saving material...' : 'Save material →'}
            </button>
          </form>
        )}

        <div className="classification-form">
          <label htmlFor="material-search">Search materials</label>
          <input
            id="material-search"
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search by material name or category..."
          />
        </div>

        {loading ? (
          <div className="placeholder-panel">
            <div className="loading-spinner" />
            <p>Loading materials from the database...</p>
          </div>
        ) : filteredMaterials.length === 0 ? (
          <div className="placeholder-panel">
            <div className="placeholder-icon">♧</div>
            <h3>{search ? 'No matching materials' : 'No materials found'}</h3>
            <p>
              {search
                ? 'Try another search term.'
                : 'Add your first material to start building the material inventory.'}
            </p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>ID</th><th>MATERIAL NAME</th><th>CATEGORY</th>
                  <th>RECYCLABLE</th><th>HAZARDOUS</th><th>INSTRUCTIONS</th>
                </tr>
              </thead>
              <tbody>
                {filteredMaterials.map((material) => (
                  <tr key={material.id}>
                    <td>{material.id}</td>
                    <td><strong>{material.name}</strong></td>
                    <td>{material.category}</td>
                    <td>
                      <span className={`status ${material.recyclable ? 'verified' : 'review'}`}>
                        <i />{material.recyclable ? 'Yes' : 'No'}
                      </span>
                    </td>
                    <td>
                      <span className={`status ${material.hazardous ? 'review' : 'verified'}`}>
                        <i />{material.hazardous ? 'Yes' : 'No'}
                      </span>
                    </td>
                    <td>{material.recycling_instructions || 'Not provided'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}

// FACILITIES MANAGEMENT — CONNECTED TO FASTAPI

function FacilitiesPage() {
  const [facilities, setFacilities] = useState([])
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [search, setSearch] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [materials, setMaterials] = useState([])
  const [materialsLoading, setMaterialsLoading] = useState(true)

  const [formData, setFormData] = useState({
    name: '',
    address: '',
    city: '',
    contact_number: '',
    capacity_kg: '',
    available_capacity_kg: '',
    verified: false,
    is_active: true,
    accepted_material_ids: [],
  })

  async function loadFacilities() {
    setLoading(true)
    setError('')

    try {
      const response = await fetch(`${API_BASE_URL}/facilities/`)
      const payload = await response.json().catch(() => [])

      if (!response.ok) {
        throw new Error(
          typeof payload.detail === 'string'
            ? payload.detail
            : `Failed to load facilities (${response.status})`
        )
      }

      if (!Array.isArray(payload)) {
        throw new Error('Unexpected response received from the facilities API.')
      }

      setFacilities(payload)
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to load facilities.'
      )
    } finally {
      setLoading(false)
    }
  }

  async function loadMaterials() {
    setMaterialsLoading(true)
    try {
      const response = await fetch(`${API_BASE_URL}/materials/`)
      const payload = await response.json().catch(() => [])
      if (!response.ok || !Array.isArray(payload)) {
        throw new Error('Unable to load materials for facility selection.')
      }
      setMaterials(payload)
    } catch (err) {
      setError(err.message || 'Unable to load materials.')
    } finally {
      setMaterialsLoading(false)
    }
  }

  useEffect(() => {
    loadFacilities()
    loadMaterials()
  }, [])

  function updateField(event) {
    const { name, value, type, checked } = event.target

    setFormData((previous) => ({
      ...previous,
      [name]: type === 'checkbox' ? checked : value,
    }))
  }

  function toggleAcceptedMaterial(materialId) {
    setFormData((previous) => {
      const selected = previous.accepted_material_ids || []
      const next = selected.includes(materialId)
        ? selected.filter((id) => id !== materialId)
        : [...selected, materialId]
      return { ...previous, accepted_material_ids: next }
    })
  }

  async function handleAddFacility(event) {
    event.preventDefault()
    setError('')
    setSuccess('')

    const totalCapacity = Number(formData.capacity_kg)
    const availableCapacity = Number(formData.available_capacity_kg)

    if (availableCapacity > totalCapacity) {
      setError('Available capacity cannot exceed total capacity.')
      return
    }

    if (totalCapacity < 0 || availableCapacity < 0) {
      setError('Capacity values cannot be negative.')
      return
    }

    setSubmitting(true)

    try {
      const response = await fetch(`${API_BASE_URL}/facilities/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name: formData.name.trim(),
          address: formData.address.trim(),
          city: formData.city.trim(),
          contact_number: formData.contact_number.trim() || null,
          capacity_kg: totalCapacity,
          available_capacity_kg: availableCapacity,
          verified: formData.verified,
          is_active: formData.is_active,
          accepted_material_ids: formData.accepted_material_ids,
        }),
      })

      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        throw new Error(
          typeof payload.detail === 'string'
            ? payload.detail
            : `Unable to create facility (${response.status})`
        )
      }

      setSuccess(`"${payload.name}" was added successfully.`)

      setFormData({
        name: '',
        address: '',
        city: '',
        contact_number: '',
        capacity_kg: '',
        available_capacity_kg: '',
        verified: false,
        is_active: true,
        accepted_material_ids: [],
      })

      setShowForm(false)
      await loadFacilities()
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to add facility.'
      )
    } finally {
      setSubmitting(false)
    }
  }

  const filteredFacilities = facilities.filter((facility) => {
    const term = search.toLowerCase()

    return (
      facility.name?.toLowerCase().includes(term) ||
      facility.city?.toLowerCase().includes(term) ||
      facility.address?.toLowerCase().includes(term)
    )
  })

  return (
    <div className="feature-page">
      <section className="panel">
        <div className="feature-heading">
          <div className="feature-icon">⌖</div>
          <div>
            <div className="banner-eyebrow">ECOSORT AI WORKSPACE</div>
            <h2>Recycling facilities</h2>
            <p>Manage recycling centers, processing capacity and facility availability.</p>
          </div>
        </div>

        <div className="section-heading">
          <div>
            <h3>Facility directory</h3>
            <p>{facilities.length} facility record(s) in the database</p>
          </div>

          <div>
            <button className="text-button" type="button" onClick={loadFacilities} disabled={loading}>
              ↻ Refresh
            </button>
            {' '}
            <button
              className="classify-submit"
              type="button"
              onClick={() => {
                setShowForm(!showForm)
                setError('')
                setSuccess('')
              }}
            >
              {showForm ? 'Cancel' : '+ Add facility'}
            </button>
          </div>
        </div>

        {error && <div className="api-error" role="alert">⚠ {error}</div>}
        {success && <div className="api-capability-note" role="status">✓ {success}</div>}

        {showForm && (
          <form className="classification-form" onSubmit={handleAddFacility}>
            <h3>Register a recycling facility</h3>

            <label htmlFor="facility-name">Facility name</label>
            <input
              id="facility-name"
              name="name"
              value={formData.name}
              onChange={updateField}
              placeholder="Example: EcoSort Recycling Center"
              minLength={2}
              maxLength={150}
              required
            />

            <label htmlFor="facility-address">Address</label>
            <input
              id="facility-address"
              name="address"
              value={formData.address}
              onChange={updateField}
              placeholder="Enter full facility address"
              minLength={5}
              required
            />

            <label htmlFor="facility-city">City</label>
            <input
              id="facility-city"
              name="city"
              value={formData.city}
              onChange={updateField}
              placeholder="Example: Ludhiana"
              minLength={2}
              maxLength={100}
              required
            />

            <label htmlFor="facility-contact">Contact number</label>
            <input
              id="facility-contact"
              name="contact_number"
              value={formData.contact_number}
              onChange={updateField}
              placeholder="Optional contact number"
              maxLength={20}
            />

            <label htmlFor="facility-capacity">Total capacity (kg)</label>
            <input
              id="facility-capacity"
              name="capacity_kg"
              type="number"
              min="0"
              step="0.01"
              value={formData.capacity_kg}
              onChange={updateField}
              required
            />

            <label htmlFor="facility-available">Available capacity (kg)</label>
            <input
              id="facility-available"
              name="available_capacity_kg"
              type="number"
              min="0"
              step="0.01"
              value={formData.available_capacity_kg}
              onChange={updateField}
              required
            />

            <label>Accepted materials</label>
            <p className="provider-footnote">Select the waste materials this facility can receive. EcoSort will use these selections when matching facilities.</p>
            {materialsLoading ? (
              <p className="provider-footnote">Loading materials...</p>
            ) : materials.length === 0 ? (
              <p className="provider-footnote">No materials are available. Add materials in the Materials section first.</p>
            ) : (
              <div className="form-meta" role="group" aria-label="Accepted materials">
                {materials.map((material) => (
                  <label key={material.id}>
                    <input
                      type="checkbox"
                      checked={(formData.accepted_material_ids || []).includes(material.id)}
                      onChange={() => toggleAcceptedMaterial(material.id)}
                    />
                    {material.name}
                  </label>
                ))}
              </div>
            )}

            <div className="form-meta">
              <label>
                <input type="checkbox" name="verified" checked={formData.verified} onChange={updateField} />
                Verified facility
              </label>
              <label>
                <input type="checkbox" name="is_active" checked={formData.is_active} onChange={updateField} />
                Active facility
              </label>
            </div>

            <button className="classify-submit" type="submit" disabled={submitting}>
              {submitting ? 'Saving facility...' : 'Save facility →'}
            </button>
          </form>
        )}

        <div className="classification-form">
          <label htmlFor="facility-search">Search facilities</label>
          <input
            id="facility-search"
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search by facility name, city or address..."
          />
        </div>

        {loading ? (
          <div className="placeholder-panel">
            <div className="loading-spinner" />
            <p>Loading facilities from the database...</p>
          </div>
        ) : filteredFacilities.length === 0 ? (
          <div className="placeholder-panel">
            <div className="placeholder-icon">⌖</div>
            <h3>{search ? 'No matching facilities' : 'No facilities found'}</h3>
            <p>
              {search
                ? 'Try another search term.'
                : 'Add your first recycling facility to the directory.'}
            </p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>ID</th><th>FACILITY</th><th>LOCATION</th>
                  <th>TOTAL CAPACITY</th><th>AVAILABLE</th>
                  <th>VERIFICATION</th><th>STATUS</th><th>CONTACT</th>
                </tr>
              </thead>
              <tbody>
                {filteredFacilities.map((facility) => (
                  <tr key={facility.id}>
                    <td>{facility.id}</td>
                    <td><strong>{facility.name}</strong></td>
                    <td>
                      <strong>{facility.city}</strong>
                      <br />
                      <small>{facility.address}</small>
                    </td>
                    <td>{Number(facility.capacity_kg || 0).toLocaleString()} kg</td>
                    <td>{Number(facility.available_capacity_kg || 0).toLocaleString()} kg</td>
                    <td>
                      <span className={`status ${facility.verified ? 'verified' : 'review'}`}>
                        <i />{facility.verified ? 'Verified' : 'Unverified'}
                      </span>
                    </td>
                    <td>
                      <span className={`status ${facility.is_active ? 'verified' : 'review'}`}>
                        <i />{facility.is_active ? 'Active' : 'Inactive'}
                      </span>
                    </td>
                    <td>{facility.contact_number || 'Not provided'}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}

// RECORDS MANAGEMENT — CONNECTED TO FASTAPI

function RecordsPage() {
  const [records, setRecords] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [search, setSearch] = useState('')

  async function loadRecords() {
    setLoading(true)
    setError('')

    try {
      const response = await fetch(`${API_BASE_URL}/waste/`)
      const payload = await response.json().catch(() => [])

      if (!response.ok) {
        throw new Error(
          typeof payload.detail === 'string'
            ? payload.detail
            : `Failed to load records (${response.status})`
        )
      }

      if (!Array.isArray(payload)) {
        throw new Error('Unexpected response received from the waste records API.')
      }

      setRecords(payload)
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to load waste records.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadRecords()
  }, [])

  function formatDate(value) {
    if (!value) return 'Not available'

    const date = new Date(value)

    if (Number.isNaN(date.getTime())) return 'Invalid date'

    return date.toLocaleString('en-IN', {
      day: '2-digit',
      month: 'short',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    })
  }

  function formatConfidence(value) {
    if (value === null || value === undefined || value === '') return '—'

    const score = Number(value)

    if (!Number.isFinite(score)) return '—'

    return `${(score <= 1 ? score * 100 : score).toFixed(1)}%`
  }

  function getStatusClass(status) {
    const normalized = String(status || '').toLowerCase()
    return normalized.includes('verified') ? 'verified' : 'review'
  }

  const filteredRecords = records.filter((record) => {
    const term = search.toLowerCase()

    return (
      String(record.id ?? '').includes(term) ||
      record.description?.toLowerCase().includes(term) ||
      record.classification?.toLowerCase().includes(term) ||
      record.input_type?.toLowerCase().includes(term) ||
      record.verification_status?.toLowerCase().includes(term)
    )
  })

  return (
    <div className="feature-page">
      <section className="panel">
        <div className="feature-heading">
          <div className="feature-icon">▤</div>
          <div>
            <div className="banner-eyebrow">ECOSORT AI WORKSPACE</div>
            <h2>Waste classification records</h2>
            <p>View and track waste records stored in the EcoSort AI database.</p>
          </div>
        </div>

        <div className="section-heading">
          <div>
            <h3>Waste record history</h3>
            <p>{records.length} record(s) stored in the database</p>
          </div>
          <button className="text-button" type="button" onClick={loadRecords} disabled={loading}>
            ↻ Refresh
          </button>
        </div>

        {error && <div className="api-error" role="alert">⚠ {error}</div>}

        <div className="classification-form">
          <label htmlFor="record-search">Search records</label>
          <input
            id="record-search"
            type="search"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
            placeholder="Search by ID, description, classification or status..."
          />
        </div>

        {loading ? (
          <div className="placeholder-panel">
            <div className="loading-spinner" />
            <p>Loading waste records from the database...</p>
          </div>
        ) : filteredRecords.length === 0 ? (
          <div className="placeholder-panel">
            <div className="placeholder-icon">▤</div>
            <h3>{search ? 'No matching records' : 'No waste records found'}</h3>
            <p>
              {search
                ? 'Try another search term.'
                : 'Waste records saved in the database will appear here.'}
            </p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>ID</th><th>WASTE DESCRIPTION</th><th>INPUT TYPE</th>
                  <th>QUANTITY</th><th>CLASSIFICATION</th><th>CONFIDENCE</th>
                  <th>VERIFICATION</th><th>CREATED AT</th>
                </tr>
              </thead>
              <tbody>
                {filteredRecords.map((record) => (
                  <tr key={record.id}>
                    <td><strong>#{record.id}</strong></td>
                    <td><strong>{record.description || 'No description'}</strong></td>
                    <td><span className="category-chip">{record.input_type || '—'}</span></td>
                    <td>
                      {Number(record.quantity_kg || 0).toLocaleString(
                        'en-IN',
                        { maximumFractionDigits: 3 }
                      )} kg
                    </td>
                    <td>{record.classification || 'Not classified'}</td>
                    <td>{formatConfidence(record.confidence_score)}</td>
                    <td>
                      <span className={`status ${getStatusClass(record.verification_status)}`}>
                        <i />{record.verification_status || 'Pending'}
                      </span>
                    </td>
                    <td>{formatDate(record.created_at)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <div className="dashboard-footnote">
        ♧ &nbsp; Showing actual waste records retrieved from the EcoSort AI database.
      </div>
    </div>
  )
}

// AI USAGE MANAGEMENT — CONNECTED TO FASTAPI

function AIUsagePage() {
  const [usage, setUsage] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  async function loadUsage() {
    setLoading(true)
    setError('')

    try {
      const response = await fetch(`${API_BASE_URL}/ai/usage`)
      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        const detail = payload.detail
        throw new Error(
          typeof detail === 'string'
            ? detail
            : detail?.message || `Failed to load AI usage (${response.status})`
        )
      }

      if (!payload.success || !payload.data) {
        throw new Error('The backend returned an unexpected AI usage response.')
      }

      setUsage(payload.data)
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Make sure FastAPI is running at http://127.0.0.1:8000.'
          : err.message || 'Unable to load AI usage information.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadUsage()
  }, [])

  function formatNumber(value) {
    const number = Number(value ?? 0)
    return Number.isFinite(number) ? number.toLocaleString('en-IN') : '0'
  }

  function formatCost(value) {
    const number = Number(value ?? 0)
    return Number.isFinite(number) ? number.toFixed(6) : '0.000000'
  }

  const providerUsage = usage?.provider_usage || {}
  const providers = Object.entries(providerUsage).sort(
    (a, b) => Number(b[1]?.total_tokens || 0) - Number(a[1]?.total_tokens || 0)
  )

  const summaryCards = [
    {
      label: 'Total AI requests',
      value: formatNumber(usage?.total_requests),
      icon: '◷',
      color: 'green',
      detail: 'Recorded provider requests',
    },
    {
      label: 'Total tokens',
      value: formatNumber(usage?.total_tokens),
      icon: '✧',
      color: 'mint',
      detail: 'Input + output tokens',
    },
    {
      label: 'Input tokens',
      value: formatNumber(usage?.total_input_tokens),
      icon: '↘',
      color: 'blue',
      detail: 'Tokens sent to AI providers',
    },
    {
      label: 'Output tokens',
      value: formatNumber(usage?.total_output_tokens),
      icon: '↗',
      color: 'gold',
      detail: 'Tokens returned by AI providers',
    },
  ]

  return (
    <div className="feature-page">
      <section className="panel">
        <div className="feature-heading">
          <div className="feature-icon">◷</div>
          <div>
            <div className="banner-eyebrow">AI OPERATIONS & MONITORING</div>
            <h2>AI usage and cost monitoring</h2>
            <p>
              Monitor recorded requests, token consumption and estimated provider costs.
            </p>
          </div>
        </div>

        <div className="section-heading">
          <div>
            <h3>Usage overview</h3>
            <p>Statistics retrieved directly from the AI usage database</p>
          </div>

          <button
            className="text-button"
            type="button"
            onClick={loadUsage}
            disabled={loading}
          >
            ↻ Refresh
          </button>
        </div>

        {error && (
          <div className="api-error" role="alert">
            ⚠ {error}
          </div>
        )}

        {loading ? (
          <div className="placeholder-panel">
            <div className="loading-spinner" />
            <p>Loading AI usage statistics from the database...</p>
          </div>
        ) : usage ? (
          <>
            <div className="stats-grid">
              {summaryCards.map((card) => (
                <article className="stat-card" key={card.label}>
                  <div className="stat-top">
                    <span>{card.label}</span>
                    <div className={`stat-icon ${card.color}`}>{card.icon}</div>
                  </div>
                  <div className="stat-value">{card.value}</div>
                  <div className="stat-bottom">
                    <span>{card.detail}</span>
                  </div>
                </article>
              ))}
            </div>

            <div className="dashboard-columns">
              <section className="panel">
                <div className="panel-heading">
                  <div>
                    <h3>Estimated AI cost</h3>
                    <p>Combined estimated cost from recorded usage</p>
                  </div>
                  <span className="stat-icon green">₹</span>
                </div>

                <div className="stat-value">
                  {formatCost(usage.total_estimated_cost)}
                </div>

                <p className="provider-footnote">
                  Cost value is calculated using the pricing configuration in the backend.
                  It is an estimate, not a provider billing statement.
                </p>
              </section>

              <section className="panel">
                <div className="panel-heading">
                  <div>
                    <h3>Token breakdown</h3>
                    <p>Input and output token totals</p>
                  </div>
                  <span className="stat-icon mint">✧</span>
                </div>

                <div className="verification-metrics">
                  <div>
                    <span>INPUT TOKENS</span>
                    <strong>{formatNumber(usage.total_input_tokens)}</strong>
                  </div>
                  <div>
                    <span>OUTPUT TOKENS</span>
                    <strong>{formatNumber(usage.total_output_tokens)}</strong>
                  </div>
                  <div>
                    <span>TOTAL TOKENS</span>
                    <strong>{formatNumber(usage.total_tokens)}</strong>
                  </div>
                </div>
              </section>
            </div>

            <section className="panel activity-panel">
              <div className="panel-heading">
                <div>
                  <h3>Provider-wise usage</h3>
                  <p>Recorded usage grouped by AI provider</p>
                </div>
                <span className="period-pill">
                  <span /> {providers.length} provider(s)
                </span>
              </div>

              {providers.length === 0 ? (
                <div className="placeholder-panel">
                  <div className="placeholder-icon">◇</div>
                  <h3>No provider usage recorded yet</h3>
                  <p>Run an AI classification to generate usage records when providers return token metadata.</p>
                </div>
              ) : (
                <div className="table-scroll">
                  <table>
                    <thead>
                      <tr>
                        <th>AI PROVIDER</th>
                        <th>REQUESTS</th>
                        <th>INPUT TOKENS</th>
                        <th>OUTPUT TOKENS</th>
                        <th>TOTAL TOKENS</th>
                        <th>ESTIMATED COST</th>
                      </tr>
                    </thead>
                    <tbody>
                      {providers.map(([provider, details]) => (
                        <tr key={provider}>
                          <td>
                            <strong>{provider}</strong>
                          </td>
                          <td>{formatNumber(details.requests)}</td>
                          <td>{formatNumber(details.input_tokens)}</td>
                          <td>{formatNumber(details.output_tokens)}</td>
                          <td>
                            <strong>{formatNumber(details.total_tokens)}</strong>
                          </td>
                          <td>{formatCost(details.estimated_cost)}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </section>

            <div className="api-capability-note">
              <span>ⓘ</span>
              Gemini, Groq and OpenRouter currently use zero-cost pricing rates in your
              backend configuration. Estimated costs will remain zero while those rates
              remain configured as free-tier rates. Update the backend pricing configuration
              if you switch to paid models or plans.
            </div>
          </>
        ) : (
          <div className="placeholder-panel">
            <div className="placeholder-icon">◷</div>
            <h3>Usage information unavailable</h3>
            <p>Refresh the page to try retrieving usage statistics again.</p>
          </div>
        )}
      </section>

      <div className="dashboard-footnote">
        ♧ &nbsp; AI usage figures are retrieved from the EcoSort AI usage tracking service.
      </div>
    </div>
  )
}

function RecyclingRequestsPage() {
  const [requests, setRequests] = useState([])
  const [wasteRecords, setWasteRecords] = useState([])
  const [facilities, setFacilities] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const [updatingId, setUpdatingId] = useState(null)

  async function loadRequests() {
    setLoading(true)
    setError('')

    try {
      const [requestResponse, wasteResponse, facilityResponse] =
        await Promise.all([
          fetch(`${API_BASE_URL}/recycling/`),
          fetch(`${API_BASE_URL}/waste/`),
          fetch(`${API_BASE_URL}/facilities/`),
        ])

      const [requestData, wasteData, facilityData] = await Promise.all([
        requestResponse.json(),
        wasteResponse.json(),
        facilityResponse.json(),
      ])

      if (!requestResponse.ok || !wasteResponse.ok || !facilityResponse.ok) {
        throw new Error('Unable to load recycling request information.')
      }

      if (
        !Array.isArray(requestData) ||
        !Array.isArray(wasteData) ||
        !Array.isArray(facilityData)
      ) {
        throw new Error('Unexpected response from the backend.')
      }

      setRequests(requestData)
      setWasteRecords(wasteData)
      setFacilities(facilityData)
    } catch (err) {
      setError(
        err instanceof TypeError
          ? 'Cannot connect to the backend. Check that FastAPI is running.'
          : err.message || 'Unable to load recycling requests.'
      )
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadRequests()
  }, [])

  async function updateStatus(requestId, newStatus) {
    setError('')
    setSuccess('')
    setUpdatingId(requestId)

    try {
      const response = await fetch(
        `${API_BASE_URL}/recycling/${requestId}/status`,
        {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ status: newStatus }),
        }
      )

      const payload = await response.json().catch(() => ({}))

      if (!response.ok) {
        throw new Error(
          typeof payload.detail === 'string'
            ? payload.detail
            : `Could not update request (${response.status})`
        )
      }

      setRequests((current) =>
        current.map((request) =>
          request.id === requestId ? payload : request
        )
      )

      setSuccess(`Request ${payload.request_code} updated to ${newStatus}.`)
    } catch (err) {
      setError(err.message || 'Unable to update request status.')
    } finally {
      setUpdatingId(null)
    }
  }

  function getStatusClass(status) {
    const value = String(status || '').toLowerCase()

    if (value === 'approved' || value === 'completed') return 'verified'
    if (value === 'rejected') return 'review'
    return 'review'
  }

  function formatDate(value) {
    if (!value) return '—'
    const date = new Date(value)
    return Number.isNaN(date.getTime())
      ? '—'
      : date.toLocaleString('en-IN', {
          day: '2-digit',
          month: 'short',
          year: 'numeric',
          hour: '2-digit',
          minute: '2-digit',
        })
  }

  const pendingCount = requests.filter(
    (request) => request.status === 'pending'
  ).length

  const approvedCount = requests.filter(
    (request) => request.status === 'approved'
  ).length

  const completedCount = requests.filter(
    (request) => request.status === 'completed'
  ).length

  return (
    <div className="feature-page">
      <section className="panel">
        <div className="feature-heading">
          <div className="feature-icon">♻</div>
          <div>
            <div className="banner-eyebrow">ECOSORT AI WORKSPACE</div>
            <h2>Recycling requests</h2>
            <p>
              View recycling requests, their associated waste records,
              selected facilities and request status.
            </p>
          </div>
        </div>

        <div className="section-heading">
          <div>
            <h3>Request management</h3>
            <p>{requests.length} request(s) stored in the database</p>
          </div>
          <button
            className="text-button"
            type="button"
            onClick={loadRequests}
            disabled={loading}
          >
            ↻ Refresh
          </button>
        </div>

        {error && (
          <div className="api-error" role="alert">⚠ {error}</div>
        )}

        {success && (
          <div className="api-capability-note" role="status">
            ✓ {success}
          </div>
        )}

        <div className="stats-grid">
          <article className="stat-card">
            <div className="stat-top">
              <span>Total requests</span>
              <div className="stat-icon green">♻</div>
            </div>
            <div className="stat-value">{requests.length}</div>
            <div className="stat-bottom">All saved requests</div>
          </article>

          <article className="stat-card">
            <div className="stat-top">
              <span>Pending</span>
              <div className="stat-icon gold">◷</div>
            </div>
            <div className="stat-value">{pendingCount}</div>
            <div className="stat-bottom">Awaiting processing</div>
          </article>

          <article className="stat-card">
            <div className="stat-top">
              <span>Approved</span>
              <div className="stat-icon blue">✓</div>
            </div>
            <div className="stat-value">{approvedCount}</div>
            <div className="stat-bottom">Approved requests</div>
          </article>

          <article className="stat-card">
            <div className="stat-top">
              <span>Completed</span>
              <div className="stat-icon mint">♧</div>
            </div>
            <div className="stat-value">{completedCount}</div>
            <div className="stat-bottom">Completed requests</div>
          </article>
        </div>

        {loading ? (
          <div className="placeholder-panel">
            <div className="loading-spinner" />
            <p>Loading recycling requests...</p>
          </div>
        ) : requests.length === 0 ? (
          <div className="placeholder-panel">
            <div className="placeholder-icon">♻</div>
            <h3>No recycling requests yet</h3>
            <p>New requests created through EcoSort will appear here.</p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>REQUEST</th>
                  <th>WASTE ITEM</th>
                  <th>FACILITY</th>
                  <th>QUANTITY</th>
                  <th>DATE</th>
                  <th>STATUS</th>
                  <th>UPDATE STATUS</th>
                </tr>
              </thead>
              <tbody>
                {requests.map((request) => {
                  const waste = wasteRecords.find(
                    (record) => record.id === request.waste_record_id
                  )

                  const facility = facilities.find(
                    (item) => item.id === request.facility_id
                  )

                  return (
                    <tr key={request.id}>
                      <td>
                        <strong>#{request.id}</strong>
                        <br />
                        <small>{request.request_code}</small>
                      </td>

                      <td>
                        <strong>
                          {waste?.classification || 'Waste record'}
                        </strong>
                        <br />
                        <small>Record #{request.waste_record_id}</small>
                      </td>

                      <td>
                        <strong>
                          {facility?.name || 'Facility unavailable'}
                        </strong>
                        <br />
                        <small>
                          {facility?.city || '—'}
                        </small>
                      </td>

                      <td>
                        {Number(request.quantity_kg).toLocaleString(
                          'en-IN',
                          { maximumFractionDigits: 3 }
                        )} kg
                      </td>

                      <td>{formatDate(request.created_at)}</td>

                      <td>
                        <span className={`status ${getStatusClass(request.status)}`}>
                          <i />
                          {request.status}
                        </span>
                      </td>

                      <td>
                        <select
                          value={request.status}
                          disabled={updatingId === request.id}
                          onChange={(event) =>
                            updateStatus(request.id, event.target.value)
                          }
                          aria-label={`Update status for ${request.request_code}`}
                        >
                          <option value="pending">Pending</option>
                          <option value="approved">Approved</option>
                          <option value="rejected">Rejected</option>
                          <option value="completed">Completed</option>
                        </select>

                        {updatingId === request.id && (
                          <small>Updating...</small>
                        )}
                      </td>
                    </tr>
                  )
                })}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <div className="dashboard-footnote">
        ♧ &nbsp; Request information is retrieved from the EcoSort AI database.
      </div>
    </div>
  )
}


function PlaceholderPage({ page }) {
  const descriptions = {
    'AI Usage': ['AI usage & cost monitoring', 'Monitor provider usage, token consumption and estimated costs.'],
  }

  const [title, description] = descriptions[page] || ['Workspace', 'Explore your EcoSort AI workspace.']

  return (
    <section className="placeholder-panel panel">
      <div className="placeholder-icon">♧</div>
      <div className="banner-eyebrow">ECOSORT AI WORKSPACE</div>
      <h2>{title}</h2>
      <p>{description}</p>
      <span className="coming-soon">UI SECTION IN PROGRESS</span>
    </section>
  )
}

function Dashboard({ onLogout }) {
  const [activePage, setActivePage] = useState('Overview')
  const [lastClassification, setLastClassification] = useState(null)

  return (
    <div className="app-shell">
      <Sidebar
        activePage={activePage}
        setActivePage={setActivePage}
        onLogout={onLogout}
      />

      <main className="main-area">
        <header className="topbar">
          <div className="breadcrumb">
            <span>Workspace</span><b>/</b><strong>{activePage}</strong>
          </div>
          <div className="topbar-right">
            <div className="system-status"><i /> Backend connection ready</div>
            <button className="notification-button" aria-label="Notifications">♧<i /></button>
            <div className="topbar-avatar">EA</div>
          </div>
        </header>

        <div className="page-content">
          <div className="page-title-row">
            <div>
              <div className="page-date">SUNDAY, NOVEMBER 29, 2026</div>
              <h1>{activePage === 'Overview' ? 'Dashboard' : activePage}</h1>
            </div>
            <div className="page-title-actions">
              <span className="environment-tag">🌱 Sustainable operations</span>
            </div>
          </div>

          {activePage === 'Overview' ? (
            <Overview setActivePage={setActivePage} />
          ) : activePage === 'AI Classification' ? (
            <ClassificationPage onClassificationComplete={setLastClassification} />
          ) : activePage === 'AI Verification' ? (
            <VerificationPage
              lastClassification={lastClassification}
              onGoToClassification={() => setActivePage('AI Classification')}
            />
          ) : activePage === 'Materials' ? (
            <MaterialsPage />
          ) : activePage === 'Facilities' ? (
            <FacilitiesPage />
          ) : activePage === 'Records' ? (
            <RecordsPage />
          ) : activePage === 'AI Usage' ? (
            <AIUsagePage />
          ) : activePage === 'Recycling Requests' ? (
            <RecyclingRequestsPage />
          ) : (
            <PlaceholderPage page={activePage} />
          )}
        </div>
      </main>
    </div>
  )
}

function App() {
  const [loggedIn, setLoggedIn] = useState(false)

  return loggedIn
    ? <Dashboard onLogout={() => setLoggedIn(false)} />
    : <Login onLogin={() => setLoggedIn(true)} />
}

export default App
