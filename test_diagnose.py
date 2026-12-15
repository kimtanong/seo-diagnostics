import unittest
from diagnose import check
SITE='https://example.com'
MAP=SITE+'/sitemap.xml'
ROBOTS='Sitemap: '+MAP
def xml(*urls):
    return ('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>').encode()
class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertFalse(check(xml(SITE+'/'),ROBOTS,SITE,MAP)['issues'])
    def test_duplicate_origin_robots(self):
        self.assertEqual(len(check(xml(SITE+'/',SITE+'/','http://example.com/'),' ',SITE,MAP)['issues']),3)
    def test_dtd(self):
        with self.assertRaises(ValueError): check(b'<!DOCTYPE urlset><urlset/>',ROBOTS,SITE,MAP)
    def test_namespace(self):
        with self.assertRaises(ValueError): check(b'<urlset/>',ROBOTS,SITE,MAP)
