/**
 * Backend for git.kubanovak.cz/zpetna-vazba: appends one row per sent answer to Kuba's Google Sheet.
 * Setup (Kuba, once, about 3 minutes): open the Sheet > Extensions > Apps Script > paste this file > Save >
 * Deploy > New deployment > Web app, Execute as: Me, Who has access: Anyone > Authorize > copy the /exec URL to Claude.
 * The URL goes into SUBMIT_URL in zpetna-vazba/index.html. Nothing is read back: the page only writes.
 */
var SHEET_ID = '1gk7mebgHdQmqM7Wff_7zl3vQvnABSUUNK1HY6ojoE8s'; // Kuba's Drive: "Kubovo repo: zpětná vazba"
var COLS = ['kdy', 'jmeno', 'videl', 'pochopil', 'napad', 'moc', 'poslal_dal', 'slova', 'text_od_clauda', 'json'];

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var d = JSON.parse(e.postData.contents || '{}');
    var json = JSON.stringify(d);
    if (json.length > 40000) return out_({ ok: false, error: 'too_big' });
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
    if (sh.getLastRow() === 0) sh.appendRow(COLS);
    var s = function (v, n) { return String(Array.isArray(v) ? v.join(', ') : (v || '')).slice(0, n || 500); };
    sh.appendRow([new Date(), s(d.jmeno, 60), s(d.videl), s(d.pochopil), s(d.napad), s(d.moc), s(d.dal), s(d.slova, 4000), s(d.claude, 20000), json]);
    return out_({ ok: true });
  } finally { lock.releaseLock(); }
}

function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
