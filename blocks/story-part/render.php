<?php
/**
 * One part of the current Client Story.
 *
 * @var array    $attributes Block attributes.
 * @var WP_Block $block      Block instance.
 */

defined( 'ABSPATH' ) || exit;

$id = $block->context['postId'] ?? get_the_ID();
if ( ! $id || 'dx_story' !== get_post_type( $id ) ) {
	return;
}
$s    = dermatex_story( $id );
$part = $attributes['part'] ?? 'media';

if ( 'condition' === $part && $s['condition'] ) {
	echo '<p class="dx-eyebrow">' . esc_html( $s['condition'] ) . '</p>';
} elseif ( 'quote' === $part && $s['quote'] ) {
	echo '<p class="dx-lede dx-story-quote">“' . esc_html( $s['quote'] ) . '”</p>';
} elseif ( 'media' === $part ) {
	$m = dermatex_story_media( $s, '' );
	if ( $m ) {
		echo '<div class="dx-story-media">' . $m . '</div>'; // phpcs:ignore WordPress.Security.EscapeOutput
		echo '<p class="dx-note">' . esc_html__( 'Photos of a Dermatex client, shared with permission. Individual results vary.', 'dermatex' ) . '</p>';
	}
} elseif ( 'video' === $part && $s['video'] ) {
	printf(
		'<div class="dx-video16"><iframe src="https://www.youtube-nocookie.com/embed/%s" title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>',
		esc_attr( $s['video'] ),
		esc_attr( sprintf( /* translators: %s: name */ __( '%s’s story, video', 'dermatex' ), $s['name'] ) )
	);
}
