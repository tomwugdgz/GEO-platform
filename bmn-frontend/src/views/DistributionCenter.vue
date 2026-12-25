<template>
  <div class="distribution-center">
    <!-- ═══ Header ═══ -->
    <div class="header">
      <div>
        <h2>多平台分发中心</h2>
        <p class="description">创建分发任务、选择渠道、跟踪发布状态（151+ 家主流媒体）</p>
      </div>
      <div class="header-actions">
        <span v-if="currentBrand" class="slug-chip">{{ currentBrand }}</span>
        <button @click="seedChannels" :disabled="seeding" class="btn-secondary">{{ seeding ? '初始化中...' : '⚡ 初始化渠道库' }}</button>
        <button @click="openCreateTaskDialog" class="btn-primary">+ 新建分发任务</button>
      </div>
    </div>

    <!-- ═══ Brand Selector ═══ -->
    <div v-if="!currentBrand" class="brand-selector">
      <label>选择品牌：</label>
      <select v-model="selectedBrandId" @change="onBrandChange">
        <option value="">-- 请选择 --</option>
        <option v-for="b in brands" :key="b.id" :value="b.id">{{ b.name }}</option>
      </select>
    </div>

    <!-- ═══ Tabs ═══ -->
    <el-tabs v-model="activeTab" type="card" class="dark-tabs">
      <el-tab-pane label="分发任务" name="tasks" />
      <el-tab-pane label="发布记录" name="records" />
      <el-tab-pane label="渠道库" name="channels" />
    </el-tabs>

    <!-- ═══ Tab 1: Tasks ═══ -->
    <div v-if="activeTab === 'tasks'">
      <div v-if="tasks.length === 0 && !loading" class="empty">
        <p>暂无分发任务</p>
        <p class="hint">点击「+ 新建分发任务」开始批量分发内容</p>
      </div>
      <div v-else class="task-list">
        <div v-for="task in tasks" :key="task.id" class="task-card">
          <div class="task-header">
            <h3>{{ task.task_name }}</h3>
            <span class="task-status-badge" :class="'status-' + task.status">
              {{ taskStatus(task.status) }}
            </span>
          </div>
          <div class="task-stats">
            <div class="stat-item">
              <span class="stat-label">文章数</span>
              <span class="stat-val">{{ (task.asset_ids || []).length }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">渠道数</span>
              <span class="stat-val">{{ (task.channel_ids || []).length }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">总条数</span>
              <span class="stat-val">{{ task.total_count }}</span>
            </div>
            <div class="stat-item highlight">
              <span class="stat-label">已上线</span>
              <span class="stat-val">{{ task.published_count }}</span>
            </div>
            <div class="stat-item danger">
              <span class="stat-label">失败</span>
              <span class="stat-val">{{ task.failed_count }}</span>
            </div>
          </div>
          <!-- Progress bar -->
          <div class="progress-bar" v-if="task.total_count > 0">
            <div
              class="progress-fill"
              :style="{ width: ((task.published_count / task.total_count) * 100) + '%' }"
            ></div>
          </div>
          <div class="task-footer">
            <span>创建于 {{ formatDate(task.created_at) }}</span>
            <span v-if="task.scheduled_at">计划发布：{{ formatDate(task.scheduled_at) }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- ═══ Tab 2: Publication Records ═══ -->
    <div v-if="activeTab === 'records'">
      <div class="filters">
        <select v-model="recFilterStatus" class="input-select" @change="loadRecords">
          <option value="">全部状态</option>
          <option value="pending">待处理</option>
          <option value="contacting">联系中</option>
          <option value="submitted">已提交</option>
          <option value="published">已上线</option>
          <option value="rejected">已驳回</option>
          <option value="withdrawn">已撤回</option>
        </select>
        <input v-model="recFilterChannel" placeholder="搜索渠道名" class="input-search" @keyup.enter="loadRecords" />
        <button @click="loadRecords" class="btn-secondary">刷新</button>
      </div>

      <table v-if="records.length > 0" class="data-table">
        <thead>
          <tr>
            <th>标题</th>
            <th>渠道</th>
            <th>所属任务</th>
            <th>状态</th>
            <th>提交日期</th>
            <th>上线 URL</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in records" :key="r.id">
            <td>{{ assetTitle(r.asset_id) }}</td>
            <td>{{ r.channel_name }}</td>
            <td>{{ r.task_name || '-' }}</td>
            <td>
              <span class="rec-status" :class="'status-' + r.status">{{ recStatusLabel(r.status) }}</span>
            </td>
            <td>{{ formatDateShort(r.submit_date) }}</td>
            <td>
              <a v-if="r.publish_url" :href="r.publish_url" target="_blank" rel="noopener" class="link">查看 →</a>
              <span v-else>-</span>
            </td>
            <td>
              <button @click="editRecord(r)" class="btn-icon" title="编辑状态">✎</button>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-else class="empty">
        <p>暂无发布记录</p>
      </div>
    </div>

    <!-- ═══ Tab 3: Channels ═══ -->
    <div v-if="activeTab === 'channels'">
      <div class="channel-summary">
        <span class="channel-count">共 {{ channels.length }} 个渠道</span>
      </div>
      <table class="data-table">
        <thead>
          <tr>
            <th>渠道名称</th>
            <th>类别</th>
            <th>权重</th>
            <th>发布方式</th>
            <th>费用/篇</th>
            <th>状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="ch in channels" :key="ch.id">
            <td>
              {{ ch.name }}
              <a v-if="ch.contact_info?.url" :href="ch.contact_info.url" target="_blank" rel="noopener" class="ext-link">↗</a>
            </td>
            <td>{{ channelCategoryLabel(ch.category) }}</td>
            <td><span class="tier-badge tier-{{ ch.tier }}">T{{ ch.tier }}</span></td>
            <td>{{ publishMethodLabel(ch.publish_method) }}</td>
            <td>{{ ch.cost_per_article != null ? '¥' + ch.cost_per_article : '免费' }}</td>
            <td>
              <span :class="['active-indicator', ch.is_active ? 'active' : 'inactive']">
                {{ ch.is_active ? '启用' : '禁用' }}
              </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- ═══ New Task Dialog ═══ -->
    <el-dialog v-model="taskDialogVisible" title="新建分发任务" width="700px" top="5vh">
      <el-form :model="taskForm" label-width="100px" label-position="left">
        <el-form-item label="任务名称" required>
          <el-input v-model="taskForm.task_name" placeholder="如：尊宝比萨新品全平台推广" />
        </el-form-item>
        <el-form-item label="选择内容">
          <el-select v-model="taskForm.asset_ids" multiple filterable placeholder="搜索并选择文章资产" style="width: 100%;">
            <el-option v-for="a in availableAssets" :key="a.id" :label="a.title" :value="a.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="选择渠道">
          <el-select v-model="taskForm.channel_ids" multiple filterable placeholder="搜索并选择渠道" style="width: 100%;">
            <el-option v-for="ch in channels" :key="ch.id" :label="ch.name + ' (' + channelCategoryLabel(ch.category) + ')'" :value="ch.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="计划发布时间">
          <el-date-picker v-model="taskForm.scheduled_at" type="datetime" format="YYYY-MM-DD HH:mm" />
        </el-form-item>
      </el-form>
      <template #footer>
        <div style="color: #888; font-size: 0.8rem; text-align: right; margin-bottom: 0.5rem;">
          将生成 {{ taskForm.asset_ids.length }} × {{ taskForm.channel_ids.length }} = <strong style="color:#4ade80;">{{ taskForm.asset_ids.length * taskForm.channel_ids.length || 0 }}</strong> 条发布记录
        </div>
        <el-button @click="taskDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="createTask" :loading="creating">创建任务</el-button>
      </template>
    </el-dialog>

    <!-- ═══ Edit Record Dialog ═══ -->
    <el-dialog v-model="recordDialogVisible" title="更新发布记录" width="500px">
      <el-form :model="recordForm" label-width="90px" label-position="left">
        <el-form-item label="状态">
          <el-select v-model="recordForm.status">
            <el-option label="待处理" value="pending" />
            <el-option label="联系中" value="contacting" />
            <el-option label="已提交" value="submitted" />
            <el-option label="已上线" value="published" />
            <el-option label="已驳回" value="rejected" />
            <el-option label="已撤回" value="withdrawn" />
          </el-select>
        </el-form-item>
        <el-form-item label="上线 URL">
          <el-input v-model="recordForm.publish_url" placeholder="https://..." />
        </el-form-item>
        <el-form-item label="驳回原因">
          <el-input v-model="recordForm.rejection_reason" type="textarea" :rows="2" />
        </el-form-item>
        <el-form-item label="备注">
          <el-input v-model="recordForm.operator_notes" type="textarea" :rows="2" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="recordDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveRecord" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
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
    brands.value = []
  }
}

function onBrandChange() {
  const brand = brands.value.find(b => b.id === selectedBrandId.value)
  currentBrand.value = brand?.name || ''
  loadTasks()
  loadRecords()
}

// ── Tab state ──
const activeTab = ref('tasks')

// ── Channels ──
const channels = ref([])
const seeding = ref(false)

async function loadChannels() {
  try {
    const { data } = await api.get('/api/v2/geo/assets/channels')
    channels.value = Array.isArray(data) ? data : []
  } catch (e) {
    channels.value = []
  }
}

async function seedChannels() {
  seeding.value = true
  try {
    await api.post('/api/v2/geo/assets/channels/seed')
    await loadChannels()
  } catch (e) {
    alert('种子化失败：' + (e.response?.data?.detail || e.message))
  } finally {
    seeding.value = false
  }
}

// ── Tasks ──
const tasks = ref([])
const loading = ref(false)
const creating = ref(false)
const taskDialogVisible = ref(false)
const availableAssets = ref([])

const taskForm = reactive({
  task_name: '',
  asset_ids: [],
  channel_ids: [],
  scheduled_at: null,
})

async function loadTasks() {
  if (!selectedBrandId.value) return
  loading.value = true
  try {
    const { data } = await api.get('/api/v2/geo/assets/dist-tasks', {
      params: { brand_id: selectedBrandId.value },
    })
    tasks.value = Array.isArray(data) ? data : []
  } catch (e) {
    tasks.value = []
  } finally {
    loading.value = false
  }
}

async function loadAvailableAssets() {
  if (!selectedBrandId.value) return
  try {
    const { data } = await api.get('/api/v2/geo/assets', {
      params: { brand_id: selectedBrandId.value, limit: 200 },
    })
    availableAssets.value = Array.isArray(data) ? data : []
  } catch (e) {
    availableAssets.value = []
  }
}

function openCreateTaskDialog() {
  if (!selectedBrandId.value) {
    alert('请先选择品牌')
    return
  }
  taskForm.task_name = ''
  taskForm.asset_ids = []
  taskForm.channel_ids = []
  taskForm.scheduled_at = null
  taskDialogVisible.value = true
  // Load assets & channels for selector
  loadAvailableAssets()
  if (!channels.value.length) loadChannels()
}

async function createTask() {
  if (!taskForm.task_name.trim()) {
    alert('请输入任务名称')
    return
  }
  if (!taskForm.asset_ids.length || !taskForm.channel_ids.length) {
    alert('请至少选择一个内容和一个渠道')
    return
  }
  creating.value = true
  try {
    await api.post('/api/v2/geo/assets/dist-tasks', {
      ...taskForm,
      brand_id: selectedBrandId.value,
    })
    taskDialogVisible.value = false
    await loadTasks()
  } catch (e) {
    alert('创建失败：' + (e.response?.data?.detail || e.message))
  } finally {
    creating.value = false
  }
}

// ── Publication Records ──
const records = ref([])
const saving = ref(false)
const recordDialogVisible = ref(false)
const editingRecord = ref(null)
const assetTitleMap = ref({})
const recFilterStatus = ref('')
const recFilterChannel = ref('')

const recordForm = reactive({
  status: 'pending',
  publish_url: '',
  rejection_reason: '',
  operator_notes: '',
})

async function loadRecords() {
  if (!selectedBrandId.value) return
  try {
    const { data } = await api.get('/api/v2/geo/assets/pub-records', {
      params: {
        brand_id: selectedBrandId.value,
        status: recFilterStatus.value || undefined,
        channel_name: recFilterChannel.value || undefined,
        limit: 200,
      },
    })
    records.value = Array.isArray(data) ? data : []
    // Cache asset titles
    for (const r of records.value) {
      if (r.asset_id && !assetTitleMap.value[r.asset_id]) {
        assetTitleMap.value[r.asset_id] = '加载中...'
      }
    }
  } catch (e) {
    records.value = []
  }
}

function assetTitle(assetId) {
  // Try to find in cache or from availableAssets
  const a = availableAssets.value.find(x => x.id === assetId)
  if (a) return a.title
  return assetId ? `Asset ${String(assetId).slice(0, 8)}...` : '-'
}

function editRecord(r) {
  editingRecord.value = r
  recordForm.status = r.status
  recordForm.publish_url = r.publish_url || ''
  recordForm.rejection_reason = r.rejection_reason || ''
  recordForm.operator_notes = r.operator_notes || ''
  recordDialogVisible.value = true
}

async function saveRecord() {
  saving.value = true
  try {
    await api.put(`/api/v2/geo/assets/pub-records/${editingRecord.value.id}`, recordForm)
    recordDialogVisible.value = false
    await loadRecords()
  } catch (e) {
    alert('保存失败：' + (e.response?.data?.detail || e.message))
  } finally {
    saving.value = false
  }
}

// ── Labels ──
function taskStatus(s) {
  const map = { pending: '待启动', in_progress: '进行中', completed: '已完成', cancelled: '已取消' }
  return map[s] || s
}

function recStatusLabel(s) {
  const map = { pending: '待处理', contacting: '联系中', submitted: '已提交', published: '已上线', rejected: '已驳回', withdrawn: '已撤回' }
  return map[s] || s
}

function channelCategoryLabel(c) {
  const map = { central_media: '中央媒体', local_portal: '门户网站', social: '社交媒体', self_media: '自媒体', industry_media: '行业媒体' }
  return map[c] || c
}

function publishMethodLabel(m) {
  const map = { manual: '人工', api: 'API 接口', feed: 'Feed 推送' }
  return map[m] || m
}

function formatDate(d) {
  if (!d) return '-'
  try { return new Date(d).toLocaleString('zh-CN') } catch { return d }
}

function formatDateShort(d) {
  if (!d) return '-'
  try { return new Date(d).toLocaleDateString('zh-CN') } catch { return d }
}

onMounted(() => {
  loadTenantsAndBrands()
  loadChannels()
  loadTasks()
})
</script>

<style scoped>
.distribution-center {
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
  background: rgba(255,255,255,0.08);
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
  background: rgba(255,255,255,0.03);
  border-radius: 8px;
}

.brand-selector label {
  color: #ccc;
  font-weight: 600;
}

/* ── Dark tabs ── */
.dark-tabs {
  margin-bottom: 1.5rem;
}

:deep(.dark-tabs .el-tabs__item) {
  color: #888 !important;
  background: transparent !important;
  border-color: rgba(255,255,255,0.1) !important;
}

:deep(.dark-tabs .el-tabs__item.is-active) {
  color: #e0e0e0 !important;
  border-color: #6366f1 !important;
}

:deep(.dark-tabs .el-tabs__header) {
  border-color: rgba(255,255,255,0.08) !important;
}

/* ── Buttons & inputs ── */
.btn-primary {
  background: #6366f1;
  color: #fff;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
}

.btn-primary:hover { background: #4f46e5; }

.btn-secondary {
  background: rgba(255,255,255,0.08);
  color: #ccc;
  border: 1px solid rgba(255,255,255,0.15);
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.85rem;
}

.input-search,
.input-select {
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(255,255,255,0.15);
  color: #e0e0e0;
  padding: 0.5rem 0.75rem;
  border-radius: 6px;
  font-size: 0.9rem;
}

/* ── Filters ── */
.filters {
  display: flex;
  gap: 0.75rem;
  margin-bottom: 1rem;
  flex-wrap: wrap;
}

/* ── Empty state ── */
.empty {
  text-align: center;
  padding: 4rem 2rem;
  color: #888;
}

.empty .hint { font-size: 0.85rem; margin-top: 0.5rem; }

/* ── Task list ── */
.task-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 1rem;
}

.task-card {
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.1);
  border-radius: 8px;
  padding: 1.25rem;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.75rem;
}

.task-header h3 {
  color: #e0e0e0;
  margin: 0;
  font-size: 1rem;
}

.task-status-badge {
  padding: 0.2rem 0.6rem;
  border-radius: 4px;
  font-size: 0.75rem;
}

.status-pending { background: rgba(255,255,255,0.1); color: #888; }
.status-in_progress { background: rgba(59,130,246,0.2); color: #60a5fa; }
.status-completed { background: rgba(74,222,128,0.2); color: #4ade80; }
.status-cancelled { background: rgba(239,68,68,0.2); color: #ef4444; }

.task-stats {
  display: flex;
  gap: 1.5rem;
  margin-bottom: 0.75rem;
}

.stat-item {
  text-align: center;
}

.stat-label {
  display: block;
  font-size: 0.7rem;
  color: #888;
  text-transform: uppercase;
}

.stat-val {
  display: block;
  font-size: 1.3rem;
  font-weight: 700;
  color: #e0e0e0;
}

.stat-item.highlight .stat-val { color: #4ade80; }
.stat-item.danger .stat-val { color: #ef4444; }

.progress-bar {
  height: 6px;
  background: rgba(255,255,255,0.06);
  border-radius: 3px;
  overflow: hidden;
  margin-bottom: 0.5rem;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #6366f1, #4ade80);
  border-radius: 3px;
  transition: width 0.3s ease;
}

.task-footer {
  display: flex;
  justify-content: space-between;
  font-size: 0.75rem;
  color: #666;
}

/* ── Data table ── */
.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.85rem;
}

.data-table thead th {
  background: rgba(255,255,255,0.05);
  color: #aaa;
  font-weight: 600;
  text-align: left;
  padding: 0.6rem 0.75rem;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.data-table tbody td {
  padding: 0.6rem 0.75rem;
  border-bottom: 1px solid rgba(255,255,255,0.05);
  color: #ccc;
}

.data-table tbody tr:hover {
  background: rgba(255,255,255,0.03);
}

.link {
  color: #6366f1;
  text-decoration: none;
}

.ext-link {
  color: #6366f1;
  text-decoration: none;
  font-size: 0.8rem;
  margin-left: 0.3rem;
}

.rec-status {
  padding: 0.15rem 0.4rem;
  border-radius: 3px;
  font-size: 0.75rem;
}

.rec-status.status-pending { background: rgba(255,255,255,0.1); color: #888; }
.rec-status.status-contacting { background: rgba(245,158,11,0.2); color: #fbbf24; }
.rec-status.status-submitted { background: rgba(59,130,246,0.2); color: #60a5fa; }
.rec-status.status-published { background: rgba(74,222,128,0.2); color: #4ade80; }
.rec-status.status-rejected { background: rgba(239,68,68,0.2); color: #ef4444; }
.rec-status.status-withdrawn { background: rgba(255,255,255,0.05); color: #555; }

.btn-icon {
  background: none;
  border: none;
  color: #888;
  cursor: pointer;
  font-size: 0.9rem;
  padding: 0.2rem 0.4rem;
  border-radius: 4px;
}

.btn-icon:hover {
  background: rgba(255,255,255,0.1);
  color: #e0e0e0;
}

/* ── Channel summary ── */
.channel-summary {
  margin-bottom: 1rem;
  padding: 0.5rem 1rem;
  background: rgba(255,255,255,0.03);
  border-radius: 6px;
  display: inline-block;
}

.channel-count {
  color: #aaa;
  font-size: 0.85rem;
}

.tier-badge {
  display: inline-block;
  padding: 0.1rem 0.35rem;
  border-radius: 3px;
  font-size: 0.7rem;
  font-weight: 700;
}

.tier-1 { background: #6366f1; color: #fff; }
.tier-2 { background: #f59e0b; color: #000; }
.tier-3 { background: rgba(255,255,255,0.15); color: #888; }

.active-indicator {
  font-size: 0.75rem;
}

.active-indicator.active { color: #4ade80; }
.active-indicator.inactive { color: #555; }
</style>
