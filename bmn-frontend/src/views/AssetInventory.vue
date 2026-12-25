<template>
  <div class="asset-inventory">
    <!-- ═══ Header ═══ -->
    <div class="header">
      <div>
        <h2>内容资产沉淀</h2>
        <p class="description">登记官网/媒体发布记录、截图存证、大模型引用截图</p>
      </div>
      <div class="header-actions">
        <span v-if="currentBrand" class="slug-chip">{{ currentBrand }}</span>
        <button @click="openCreateDialog" class="btn-primary">+ 新增资产</button>
      </div>
    </div>

    <!-- ═══ 品牌选择器 ═══ -->
    <div v-if="!currentBrand" class="brand-selector">
      <label>选择品牌：</label>
      <select v-model="selectedBrandId" @change="onBrandChange">
        <option value="">-- 请选择 --</option>
        <option v-for="b in brands" :key="b.id" :value="b.id">{{ b.name }}</option>
      </select>
      <span v-if="!brands.length" class="hint">尚未加载品牌列表，请确认后端是否可用</span>
    </div>

    <!-- ═══ 聚合看板 ═══ -->
    <div v-if="summary" class="dashboard-cards">
      <div class="dash-card">
        <div class="card-value">{{ summary.total_assets || 0 }}</div>
        <div class="card-label">内容资产总数</div>
      </div>
      <div class="dash-card">
        <div class="card-value" style="color: #4ade80;">{{ summary.pub_by_status?.published || 0 }}</div>
        <div class="card-label">已上线发布</div>
      </div>
      <div class="dash-card">
        <div class="card-value" style="color: #f59e0b;">{{ (summary.pub_total_records || 0) - (summary.pub_by_status?.published || 0) }}</div>
        <div class="card-label">待处理发布</div>
      </div>
      <div class="dash-card highlight">
        <div class="card-value">{{ summary.ai_cited_count || 0 }}</div>
        <div class="card-label">AI 引用证据</div>
      </div>
    </div>

    <!-- ═══ 筛选栏 ═══ -->
    <div class="filters">
      <input v-model="filterPlatform" placeholder="搜索平台（如人民网）" class="input-search" />
      <select v-model="filterType" class="input-select">
        <option value="">全部类型</option>
        <option value="article">文章</option>
        <option value="video">视频</option>
        <option value="whitepaper">白皮书</option>
        <option value="infographic">信息图</option>
        <option value="press_release">新闻稿</option>
      </select>
      <select v-model="filterStatus" class="input-select">
        <option value="">全部状态</option>
        <option value="draft">草稿</option>
        <option value="published">已发布</option>
        <option value="cited">被 AI 引用</option>
        <option value="archived">已归档</option>
        <option value="rejected">已驳回</option>
      </select>
      <button @click="loadAssets" :disabled="loading" class="btn-secondary">刷新</button>
    </div>

    <!-- ═══ 空态 ═══ -->
    <div v-if="!loading && assets.length === 0 && currentBrand" class="empty">
      <p>暂无内容资产记录</p>
      <p class="hint">点击「+ 新增资产」开始登记发布记录或上传 AI 引用截图</p>
    </div>

    <!-- ═══ 资产列表 ═══ -->
    <div v-if="assets.length > 0" class="asset-list">
      <div v-for="asset in assets" :key="asset.id" class="asset-card">
        <div class="asset-card-header">
          <span class="asset-type-badge" :class="'type-' + asset.asset_type">
            {{ typeLabel(asset.asset_type) }}
          </span>
          <span class="status-badge" :class="'status-' + asset.status">
            {{ statusLabel(asset.status) }}
          </span>
          <span class="platform-tag" v-if="asset.source_platform">{{ asset.source_platform }}</span>
          <div class="asset-card-actions">
            <button @click="editAsset(asset)" class="btn-icon" title="编辑">✎</button>
            <button @click="deleteAssetConfirm(asset)" class="btn-icon danger" title="删除">✕</button>
          </div>
        </div>

        <h3 class="asset-title">{{ asset.title }}</h3>

        <div class="asset-meta">
          <span v-if="asset.url">🔗 <a :href="asset.url" target="_blank" rel="noopener">{{ shortenUrl(asset.url) }}</a></span>
          <span v-if="asset.publish_date">📅 {{ formatDate(asset.publish_date) }}</span>
          <span v-if="asset.geo_score_snapshot !== null && asset.geo_score_snapshot !== undefined">⭐ GEO {{ asset.geo_score_snapshot.toFixed(1) }}</span>
        </div>

        <!-- AI 引用截图证据 -->
        <div v-if="asset.ai_citation_screenshot_urls?.length" class="evidence-section">
          <strong>AI 引用证据（{{ asset.ai_citation_screenshot_urls.length }} 条）：</strong>
          <div class="evidence-thumbnails">
            <img
              v-for="(url, i) in asset.ai_citation_screenshot_urls.slice(0, 4)"
              :key="i"
              :src="url"
              :alt="'AI 引用截图 ' + (i+1)"
              class="thumb"
            />
          </div>
          <span v-if="asset.ai_citation_screenshot_urls.length > 4" class="more-hint">…还有 {{ asset.ai_citation_screenshot_urls.length - 4 }} 条</span>
        </div>

        <!-- 存证文件 -->
        <div v-if="asset.evidence_file_urls?.length" class="evidence-files">
          <strong>存证文件：</strong>
          <ul>
            <li v-for="(url, i) in asset.evidence_file_urls" :key="i">
              <a :href="url" target="_blank" rel="noopener">{{ url.split('/').pop() || '未命名' }}</a>
            </li>
          </ul>
        </div>

        <!-- Tags -->
        <div v-if="asset.tags?.length" class="tags">
          <span v-for="tag in asset.tags" :key="tag" class="tag">{{ tag }}</span>
        </div>

        <p v-if="asset.notes" class="notes">{{ asset.notes }}</p>
      </div>
    </div>

    <!-- ═══ 新增/编辑弹窗 ═══ -->
    <el-dialog v-model="dialogVisible" :title="editingAsset ? '编辑内容资产' : '新增内容资产'" width="600px" top="5vh">
      <el-form :model="form" label-width="100px" label-position="left">
        <el-form-item label="标题" required>
          <el-input v-model="form.title" placeholder="文章/视频标题" />
        </el-form-item>
        <el-form-item label="类型">
          <el-select v-model="form.asset_type">
            <el-option label="文章" value="article" />
            <el-option label="视频" value="video" />
            <el-option label="白皮书" value="whitepaper" />
            <el-option label="信息图" value="infographic" />
            <el-option label="新闻稿" value="press_release" />
          </el-select>
        </el-form-item>
        <el-form-item label="来源平台">
          <el-input v-model="form.source_platform" placeholder="如人民网、新华网等" />
        </el-form-item>
        <el-form-item label="发布 URL">
          <el-input v-model="form.url" placeholder="https://..." />
        </el-form-item>
        <el-form-item label="发布日期">
          <el-date-picker v-model="form.publish_date" type="datetime" format="YYYY-MM-DD HH:mm" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.status">
            <el-option label="草稿" value="draft" />
            <el-option label="已发布" value="published" />
            <el-option label="被AI引用" value="cited" />
            <el-option label="已归档" value="archived" />
            <el-option label="已驳回" value="rejected" />
          </el-select>
        </el-form-item>
        <el-form-item label="正文摘要">
          <el-input v-model="form.body_md" type="textarea" :rows="3" placeholder="可选" />
        </el-form-item>
        <el-form-item label="GEO 得分">
          <el-input-number v-model="form.geo_score_snapshot" :min="0" :max="100" :step="0.1" />
        </el-form-item>
        <el-form-item label="AI 引用截图">
          <div style="display: flex; gap: 4px; align-items: center; margin-bottom: 8px;">
            <el-input v-model="newScreenshotUrl" placeholder="粘贴截图 URL" size="small" />
            <el-button size="small" @click="addScreenshotUrl">添加</el-button>
          </div>
          <div v-if="form.ai_citation_screenshot_urls.length" class="screenshot-list">
            <div v-for="(u, i) in form.ai_citation_screenshot_urls" :key="i" class="screenshot-entry">
              <span class="screen-thumb-text">#{{ i + 1 }} — {{ u.substring(0, 60) }}...</span>
              <el-button size="small" type="danger" link @click="removeScreenshot(i)">删除</el-button>
            </div>
          </div>
        </el-form-item>
        <el-form-item label="标签">
          <el-input v-model="tagsInput" placeholder="用逗号分隔，如 GEO优化,豆包推荐" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="form.notes" type="textarea" :rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveAsset" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import api from '@/api/axios'
import { getTenants, getBrands } from '@/api/geo'

// ── Brand context ──
const tenants = ref([])
const brands = ref([])
const selectedTenantId = ref('')
const selectedBrandId = ref('')
const currentBrand = ref('')

async function loadTenantsAndBrands() {
  try {
    const tList = await getTenants()
    tenants.value = Array.isArray(tList) ? tList : []
    if (tenants.value.length && !selectedTenantId.value) {
      selectedTenantId.value = tenants.value[0].id
      await loadBrands(selectedTenantId.value)
    }
  } catch (e) {
    console.warn('加载租户失败:', e.message)
  }
}

async function loadBrands(tid) {
  try {
    const bList = await getBrands(tid)
    brands.value = Array.isArray(bList) ? bList : []
  } catch (e) {
    console.warn('加载品牌失败:', e.message)
    brands.value = []
  }
}

function onBrandChange() {
  const brand = brands.value.find(b => b.id === selectedBrandId.value)
  currentBrand.value = brand?.name || ''
  loadAssets()
  loadSummary()
}

// ── Assets state ──
const assets = ref([])
const loading = ref(false)
const saving = ref(false)
const dialogVisible = ref(false)
const editingAsset = ref(null)
const newScreenshotUrl = ref('')
const tagsInput = ref('')

const filterPlatform = ref('')
const filterType = ref('')
const filterStatus = ref('')

// ── Summary dashboard ──
const summary = ref(null)

async function loadSummary() {
  if (!selectedBrandId.value) return
  try {
    const { data } = await api.get(`/api/v2/geo/assets/dashboard-summary`, {
      params: { brand_id: selectedBrandId.value },
    })
    summary.value = data
  } catch (e) {
    summary.value = null
  }
}

// ── API calls ──
async function loadAssets() {
  if (!selectedBrandId.value) return
  loading.value = true
  try {
    const { data } = await api.get('/api/v2/geo/assets', {
      params: {
        brand_id: selectedBrandId.value,
        source_platform: filterPlatform.value || undefined,
        asset_type: filterType.value || undefined,
        status: filterStatus.value || undefined,
      },
    })
    assets.value = Array.isArray(data) ? data : []
  } catch (e) {
    assets.value = []
  } finally {
    loading.value = false
  }
}

const emptyForm = () => ({
  title: '',
  asset_type: 'article',
  source_platform: '',
  url: '',
  publish_date: null,
  status: 'draft',
  body_md: '',
  geo_score_snapshot: null,
  ai_citation_screenshot_urls: [],
  evidence_file_urls: [],
  tags: [],
  notes: '',
})

const form = reactive(emptyForm())

function openCreateDialog() {
  if (!selectedBrandId.value) {
    alert('请先选择品牌')
    return
  }
  Object.assign(form, emptyForm())
  editingAsset.value = null
  tagsInput.value = ''
  dialogVisible.value = true
}

function editAsset(asset) {
  Object.assign(form, {
    title: asset.title,
    asset_type: asset.asset_type,
    source_platform: asset.source_platform || '',
    url: asset.url || '',
    publish_date: asset.publish_date || null,
    status: asset.status,
    body_md: asset.body_md || '',
    geo_score_snapshot: asset.geo_score_snapshot,
    ai_citation_screenshot_urls: [...(asset.ai_citation_screenshot_urls || [])],
    evidence_file_urls: [...(asset.evidence_file_urls || [])],
    tags: [...(asset.tags || [])],
    notes: asset.notes || '',
  })
  editingAsset.value = asset
  tagsInput.value = (asset.tags || []).join(', ')
  dialogVisible.value = true
}

async function saveAsset() {
  if (!form.title.trim()) {
    alert('请输入标题')
    return
  }
  saving.value = true
  try {
    // Parse tags
    form.tags = tagsInput.value
      .split(/[,，]/)
      .map(t => t.trim())
      .filter(Boolean)

    const payload = { ...form, brand_id: selectedBrandId.value }

    if (editingAsset.value) {
      // Update
      delete payload.brand_id
      await api.put(`/api/v2/geo/assets/${editingAsset.value.id}`, payload)
    } else {
      // Create
      await api.post('/api/v2/geo/assets', payload)
    }
    dialogVisible.value = false
    await loadAssets()
    await loadSummary()
  } catch (e) {
    alert('保存失败：' + (e.response?.data?.detail || e.message))
  } finally {
    saving.value = false
  }
}

function addScreenshotUrl() {
  if (newScreenshotUrl.value.trim()) {
    form.ai_citation_screenshot_urls.push(newScreenshotUrl.value.trim())
    newScreenshotUrl.value = ''
  }
}

function removeScreenshot(idx) {
  form.ai_citation_screenshot_urls.splice(idx, 1)
}

async function deleteAssetConfirm(asset) {
  if (!confirm(`确定删除「${asset.title}」？此操作不可撤销。`)) return
  try {
    await api.delete(`/api/v2/geo/assets/${asset.id}`)
    await loadAssets()
    await loadSummary()
  } catch (e) {
    alert('删除失败：' + (e.response?.data?.detail || e.message))
  }
}

// ── Helpers ──
function typeLabel(t) {
  const map = { article: '文章', video: '视频', whitepaper: '白皮书', infographic: '信息图', press_release: '新闻稿' }
  return map[t] || t
}

function statusLabel(s) {
  const map = { draft: '草稿', published: '已发布', cited: '被AI引用', archived: '已归档', rejected: '已驳回' }
  return map[s] || s
}

function shortenUrl(url) {
  try {
    return new URL(url).host + new URL(url).pathname.substring(0, 40)
  } catch {
    return url.substring(0, 50)
  }
}

function formatDate(d) {
  if (!d) return ''
  try {
    return new Date(d).toLocaleDateString('zh-CN')
  } catch {
    return d
  }
}

onMounted(() => {
  loadTenantsAndBrands()
})
</script>

<style scoped>
.asset-inventory {
  padding: 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1.5rem;
}

.header h2 {
  color: var(--px-text, #e0e0e0);
  margin: 0 0 0.25rem;
}

.description {
  color: #888;
  font-size: 0.9rem;
  margin: 0;
}

.header-actions {
  display: flex;
  gap: 0.75rem;
  align-items: center;
}

.slug-chip {
  background: rgba(255, 255, 255, 0.08);
  padding: 0.3rem 0.75rem;
  border-radius: 6px;
  font-size: 0.8rem;
  color: #aaa;
}

.brand-selector {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
  padding: 1rem;
  background: rgba(255, 255, 255, 0.03);
  border-radius: 8px;
}

.brand-selector label {
  color: #ccc;
  font-weight: 600;
}

.brand-selector select,
.input-search,
.input-select {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: #e0e0e0;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
  font-size: 0.9rem;
}

.hint {
  color: #888;
  font-size: 0.85rem;
}

/* ── Dashboard cards ── */
.dashboard-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.dash-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  padding: 1.25rem;
  text-align: center;
}

.dash-card.highlight {
  border-color: #6366f1;
  box-shadow: 0 0 12px rgba(99, 102, 241, 0.2);
}

.card-value {
  font-size: 2rem;
  font-weight: 700;
  color: #e0e0e0;
}

.card-label {
  color: #888;
  font-size: 0.8rem;
  margin-top: 0.3rem;
}

/* ── Filters ── */
.filters {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
  flex-wrap: wrap;
}

/* ── Buttons ── */
.btn-primary {
  background: #6366f1;
  color: #fff;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-primary:hover {
  background: #4f46e5;
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.08);
  color: #ccc;
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.85rem;
}

/* ── Empty state ── */
.empty {
  text-align: center;
  padding: 4rem 2rem;
  color: #888;
}

.empty .hint {
  font-size: 0.85rem;
  margin-top: 0.5rem;
}

/* ── Asset list ── */
.asset-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(420px, 1fr));
  gap: 1rem;
}

.asset-card {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 8px;
  padding: 1.25rem;
}

.asset-card-header {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.asset-type-badge {
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
}

.type-article { background: #6366f1; color: #fff; }
.type-video { background: #ec4899; color: #fff; }
.type-whitepaper { background: #f59e0b; color: #000; }
.type-infographic { background: #10b981; color: #fff; }
.type-press_release { background: #3b82f6; color: #fff; }

.status-badge {
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
  font-size: 0.75rem;
}

.status-draft { background: rgba(255,255,255,0.1); color: #888; }
.status-published { background: rgba(74,222,128,0.2); color: #4ade80; }
.status-cited { background: rgba(99,102,241,0.2); color: #818cf8; }
.status-archived { background: rgba(255,255,255,0.05); color: #555; }
.status-rejected { background: rgba(239,68,68,0.2); color: #ef4444; }

.platform-tag {
  background: rgba(255,255,255,0.06);
  padding: 0.15rem 0.5rem;
  border-radius: 3px;
  font-size: 0.75rem;
  color: #aaa;
}

.asset-card-actions {
  margin-left: auto;
  display: flex;
  gap: 0.25rem;
}

.btn-icon {
  background: none;
  border: none;
  color: #888;
  cursor: pointer;
  font-size: 1rem;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
}

.btn-icon:hover {
  background: rgba(255,255,255,0.1);
  color: #e0e0e0;
}

.btn-icon.danger:hover {
  background: rgba(239,68,68,0.2);
  color: #ef4444;
}

.asset-title {
  color: #e0e0e0;
  font-size: 1rem;
  margin: 0 0 0.5rem;
  line-height: 1.4;
}

.asset-meta {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  font-size: 0.8rem;
  color: #888;
  margin-bottom: 0.5rem;
}

.asset-meta a {
  color: #6366f1;
  text-decoration: none;
}

.asset-meta a:hover {
  text-decoration: underline;
}

/* ── Evidence ── */
.evidence-section,
.evidence-files {
  margin-top: 0.75rem;
  padding-top: 0.75rem;
  border-top: 1px solid rgba(255,255,255,0.08);
}

.evidence-section strong,
.evidence-files strong {
  color: #ccc;
  font-size: 0.85rem;
}

.evidence-thumbnails {
  display: flex;
  gap: 0.5rem;
  margin-top: 0.5rem;
  flex-wrap: wrap;
}

.thumb {
  width: 120px;
  height: 80px;
  object-fit: cover;
  border-radius: 4px;
  border: 1px solid rgba(255,255,255,0.1);
}

.more-hint {
  color: #888;
  font-size: 0.8rem;
  margin-top: 0.3rem;
  display: block;
}

.evidence-files ul {
  margin: 0.3rem 0;
  padding-left: 1.2rem;
  color: #aaa;
  font-size: 0.8rem;
}

.evidence-files a {
  color: #6366f1;
}

/* ── Tags & Notes ── */
.tags {
  display: flex;
  gap: 0.3rem;
  flex-wrap: wrap;
  margin-top: 0.5rem;
}

.tag {
  background: rgba(99, 102, 241, 0.15);
  color: #818cf8;
  padding: 0.15rem 0.4rem;
  border-radius: 3px;
  font-size: 0.75rem;
}

.notes {
  color: #777;
  font-size: 0.8rem;
  margin-top: 0.5rem;
  line-height: 1.4;
}

.screenshot-list {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.screenshot-entry {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.screen-thumb-text {
  color: #aaa;
  font-size: 0.8rem;
  word-break: break-all;
}
</style>
