---
title: 成员
date: 2026-09-01 00:00:00
aside: false
comments: false
---

{% note info %}
队员数据位于页面下方的队员区块：每位队员是一张卡片，放进对应年级的分组中即可。新增年级时，复制一整组分组，并在左侧年级按钮中加入同样的年份。
{% endnote %}

## 指导教师

{% flink %}
- class_name:
  class_desc: 负责集训队的日常管理与带队参赛
  link_list:
    - name: 教师姓名
      link: /members/
      avatar: /img/logo.svg
      descr: 教练 · 简介待填
{% endflink %}

## 队员

<div class="roster">
<nav class="roster-years" aria-label="按年级选择">
<button type="button" class="roster-year is-active" data-year="2026">26 级</button>
<button type="button" class="roster-year" data-year="2025">25 级</button>
<button type="button" class="roster-year" data-year="2024">24 级</button>
<button type="button" class="roster-year" data-year="2023">23 级</button>
<button type="button" class="roster-year" data-year="2022">22 级</button>
<button type="button" class="roster-year" data-year="2021">21 级</button>
<button type="button" class="roster-year" data-year="2020">20 级</button>
</nav>
<div class="roster-panels">
<section class="roster-panel" data-year="2026">
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
</section>
<section class="roster-panel" data-year="2025" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
</section>
<section class="roster-panel" data-year="2024" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：擅长方向、参赛经历、个人寄语。</p></article>
</section>
<section class="roster-panel" data-year="2023" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>队员姓名</h3><p class="member-major">专业 · 待填</p><p class="member-intro">简介待填：去向或现状。</p></article>
</section>
<section class="roster-panel" data-year="2022" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>学长姓名</h3><p class="member-major">退役队员 · 去向待填</p><p class="member-intro">简介待填。</p></article>
</section>
<section class="roster-panel" data-year="2021" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>学长姓名</h3><p class="member-major">退役队员 · 去向待填</p><p class="member-intro">简介待填。</p></article>
</section>
<section class="roster-panel" data-year="2020" hidden>
<article class="member"><img src="/img/logo.svg" alt="队员头像"><h3>学长姓名</h3><p class="member-major">退役队员 · 去向待填</p><p class="member-intro">简介待填。</p></article>
</section>
</div>
</div>

<style>
.roster { display: grid; grid-template-columns: 8rem 1fr; gap: 1.5rem; align-items: start; margin-top: 1rem; }
.roster-years { display: flex; flex-direction: column; gap: .4rem; position: sticky; top: 5rem; }
.roster-year { text-align: left; padding: .5rem .9rem; border: 0; border-left: 3px solid transparent; border-radius: .5rem; background: transparent; color: var(--font-color, inherit); cursor: pointer; font-size: 1rem; }
.roster-year:hover { background: #eef7fe; }
.roster-year.is-active { border-left-color: #5aaeeb; background: #eef7fe; color: #3d97dc; font-weight: 600; }
.roster-panel[hidden] { display: none; }
.roster-panel { display: grid; grid-template-columns: repeat(auto-fill, minmax(13rem, 1fr)); gap: 1rem; }
.member { border: 1px solid #d6ecfb; border-radius: .75rem; padding: 1rem; text-align: center; background: var(--card-bg, #fff); }
.member img { width: 5rem; height: 5rem; border-radius: 50%; object-fit: cover; }
.member h3 { margin: .6rem 0 .2rem; font-size: 1.05rem; }
.member-major { margin: 0; color: #7b8ea3; font-size: .85rem; }
.member-intro { margin: .5rem 0 0; font-size: .9rem; line-height: 1.5; }
@media (max-width: 640px) {
  .roster { grid-template-columns: 1fr; }
  .roster-years { flex-direction: row; flex-wrap: wrap; position: static; }
}
</style>

<script>
document.addEventListener('click', function (event) {
  var button = event.target.closest('.roster-year');
  if (!button) return;
  var year = button.getAttribute('data-year');
  document.querySelectorAll('.roster-year').forEach(function (b) {
    b.classList.toggle('is-active', b === button);
  });
  document.querySelectorAll('.roster-panel').forEach(function (panel) {
    panel.hidden = panel.getAttribute('data-year') !== year;
  });
});
</script>
