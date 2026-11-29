import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import test from 'node:test';

const html = await fs.readFile(new URL('../team_musicscape_web/projects/2026-acc/archive/index.html', import.meta.url), 'utf8');
const press = html.split('<section class="section press" id="press">')[1]?.split('</section>')[0] || html.slice(html.indexOf('id="press"'));
const mainList = press.split('<h3>언론 보도</h3>')[1].split('</div></div>')[0];
const rows = [...mainList.matchAll(/<a class="press-row"[^>]*href="([^"]+)"[^>]*>(.*?)<\/a>/gs)];

test('archive includes both newly published November 26 articles first', () => {
  const latest = [
    ['https://www.ikoreanspirit.com/news/articleView.html?idxno=88477', 'K스피릿', '“음악은 아름다운 소리가 되기 전에 따뜻한 마음이어야 합니다”'],
    ['https://www.nc.press/news/articleView.html?idxno=631941', 'K뉴스컬쳐', '국립아시아문화전당 ‘치유의 밤’, 음악에 숲의 향 더했다...폼리스의 감각적 연출']
  ];
  for (const [index, [url, publisher, title]] of latest.entries()) {
    assert.equal(rows[index]?.[1], url, `Missing latest article: ${publisher}`);
    assert.ok(rows[index][2].includes(publisher));
    assert.ok(rows[index][2].includes(title));
    assert.ok(rows[index][2].includes('datetime="2026-11-26"'));
  }
  assert.equal(rows.length, 12);
  assert.equal(new Set(rows.map(row => row[1])).size, 12);
  const dates = rows.map(row => row[2].match(/datetime="([^"]+)"/)[1]);
  assert.deepEqual(dates, [...dates].sort().reverse());
  assert.ok(press.includes('결과보고서에 수록된 보도 10건과 이후 공개된 보도 2건'));
  assert.ok(press.includes('추가 확인한 지면 보도'));
  assert.ok(press.includes('온라인 공연 소개'));
  assert.ok(press.includes('공식 기록'));
});
