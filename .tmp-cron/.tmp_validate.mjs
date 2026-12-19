// Replica del parser de src/data/ia-salud.ts para validar el frontmatter (sin build)
import fs from 'fs'

const file = '/opt/data/LLM/ia-salud/published/2026-12-13-prescripcion-neonatal-rag-nccn-rct-diabetes-verificacion-clinica.md'
const content = fs.readFileSync(file, 'utf-8')
const fmMatch = content.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/)
if (!fmMatch) { console.error('FRONTMATTER NO PARSEA'); process.exit(1) }
const fmLines = fmMatch[1].split('\n')
const body = fmMatch[2].trim()
const data = {}
let currentKey = ''
let currentArray = []
for (const line of fmLines) {
  if (line.match(/^\s+-\s+/) && currentKey) {
    currentArray.push(line.replace(/^\s+-\s+/, '').trim().replace(/^"|"$/g, ''))
    continue
  }
  if (currentArray.length > 0) { data[currentKey] = currentArray; currentArray = []; currentKey = '' }
  const colonIdx = line.indexOf(':')
  if (colonIdx === -1) continue
  const key = line.substring(0, colonIdx).trim()
  let val = line.substring(colonIdx + 1).trim().replace(/^"|"$/g, '')
  if (val.startsWith('[') && val.endsWith(']')) {
    val = val.slice(1, -1).split(',').map(t => t.trim().replace(/^"|"$/g, ''))
  } else if (val === '' || val === '[]') { currentKey = key; currentArray = []; continue }
  if (!isNaN(Number(val)) && val !== '') val = Number(val)
  if (val === 'true') val = true
  data[key] = val
  currentKey = key
}
if (currentArray.length > 0) data[currentKey] = currentArray

const ALLOWED = ['endocrino','cardiologia','oncologia','radiologia','salud-digital','nlp-clinico','etica-gdpr','general']
const arts = (data.articles || []).map(l => {
  const p = l.split('|').map(s => s.trim())
  const cat = p[6] || 'general'
  return { title: (p[0]||'').slice(0,60), authors: p[1], journal: p[2], year: parseInt(p[3]),
           pmid: p[4], doi: p[5], category: cat, catOK: ALLOWED.includes(cat),
           parts: p.length }
})
console.log('title:', data.title ? 'OK' : 'FALTA')
console.log('date:', data.date, typeof data.date)
console.log('summary len:', data.summary?.length)
console.log('reading_time:', data.reading_time)
console.log('tags:', JSON.stringify(data.tags))
console.log('n articles:', arts.length)
let bad = 0
for (const a of arts) {
  const ok = a.parts === 7 && a.catOK && a.pmid && a.doi && a.year === 2026 && a.title && a.authors && a.journal
  if (!ok) bad++
  console.log(` ${ok ? 'OK ' : 'BAD'} | parts=${a.parts} | ${a.category} | PMID ${a.pmid} | DOI ${a.doi} | ${a.title}`)
}
console.log('body chars:', body.length, '| headings:', (body.match(/^## /gm)||[]).length)
console.log(bad === 0 && data.title && data.date === '2026-12-13' ? '\n>>> FRONTMATTER VALIDO' : '\n>>> PROBLEMAS: ' + bad)
